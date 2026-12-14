000e7a9e750fdccb4471e14dafb9e8c86ed37169
Review one task for spec compliance.

Task brief: ## Task 1: Delete both guide templates and their two install-snapshot lines

Covers design section 2.3 rows E16, E17 and E18 and section 4.2 step 1.

Remove `src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md` and `src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md` with `git rm`. In `tests/unit/test_cli_install.py`, delete the two list lines in the skills snapshot that name `sc-post-release-protocol/templates/sysop-test-guide.md` and `sc-post-release-protocol/templates/user-test-guide.md`; leave every other entry. Do this in one task because the snapshot test fails if only one side changes.

Acceptance criteria:
- Neither template exists under `src/superclaude/skills/sc-post-release-protocol/templates/`; the folder still holds `post-release-manifest.json` and `post-release-report.md`.
- `tests/unit/test_cli_install.py` no longer names either template and no other line of that file changed (`git diff` of the file shows exactly two removed lines).
- `uv run pytest tests/unit/test_cli_install.py -q` passes with both templates deleted and both snapshot lines removed.

AC ids (task T1):
T1.AC1: Neither template exists under `src/superclaude/skills/sc-post-release-protocol/templates/`; the folder still holds `post-release-manifest.json` and `post-release-report.md`.
T1.AC2: `tests/unit/test_cli_install.py` no longer names either template and no other line of that file changed (`git diff` of the file shows exactly two removed lines).
T1.AC3: `uv run pytest tests/unit/test_cli_install.py -q` passes with both templates deleted and both snapshot lines removed.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 000e7a9e750fdccb4471e14dafb9e8c86ed37169
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md b/src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md
deleted file mode 100644
index 8e37815ab..000000000
--- a/src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md
+++ /dev/null
@@ -1,78 +0,0 @@
-<!--
-Template: sysop/administrator-facing e2e human-test guide.
-Only author these if sysop-only capabilities actually exist (see workstream E). If none exist, do NOT create this file — record "no sysop surface" instead.
-A HUMAN runs this by hand. Every "expected result" MUST come from real code (cite it), never a guess.
-Replace <bracketed> text; delete these comments.
--->
-
-# Sysop E2E Test Guide — `<admin capability name>` (`<version>`)
-
-- **Capability:** `<what this admin/operator feature does, one line>`
-- **Audience:** system operator / administrator
-- **Gate:** `<how this capability is gated — role check, --admin/--debug flag, env var, privileged command. cite the gating code file:line>`
-- **Source of truth:** `<file:line / command derived from>`
-- **Est. time:** `<minutes>`
-
-## Preconditions
-
-<Concrete state required, INCLUDING the privilege/gate that unlocks this capability.>
-
-- `<version>` installed and reporting correctly
-- **Privilege/gate satisfied:** `<how the operator enables/enters the gated mode — the real mechanism>`
-- `<required config / access / target host>`
-- `<any safety note: this touches admin state, run on a non-production target, etc.>`
-
-## What you're verifying
-
-<Plain-language statement of the admin capability and what "working" means, including that the gate correctly permits the authorized operator.>
-
----
-
-## Steps
-
-### Step 1 — Enter/enable the gated capability
-
-**Do:**
-
-```bash
-<exact command / flag / role assumption that unlocks the capability>
-```
-
-**Expected result:** `<the capability becomes available / the gate opens — precise, checkable. Source: <gating code file:line>.>`
-
-**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`
-
-### Step 2 — `<admin action>`
-
-**Do:**
-
-```text
-<action>
-```
-
-**Expected result:** `<precise outcome derived from <source citation>>`
-
-**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`
-
-<!-- add steps as needed -->
-
----
-
-## Negative / gate check (recommended)
-
-Verify the capability is **not** available without the privilege — a gate that doesn't gate is a finding.
-
-| Try this (without privilege) | Expected behavior | Source | Pass/Fail |
-|---|---|---|---|
-| `<invoke the admin action as an unprivileged user>` | `<denied / hidden / errors as designed>` | `<gating file:line>` | ☐ |
-
-## Cleanup
-
-<Return to a clean state: exit the gated mode, revert any admin state changed, restore config.>
-
-## Overall result
-
-☐ **PASS** — admin capability works and is correctly gated for `<version>`
-☐ **FAIL** — see failing step(s) above
-
-**Tester:** `<name>`  **Date:** `<date>`  **Build:** `<version / commit>`
diff --git a/src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md b/src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md
deleted file mode 100644
index bd95ff2c4..000000000
--- a/src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md
+++ /dev/null
@@ -1,75 +0,0 @@
-<!--
-Template: user-facing e2e human-test guide.
-A HUMAN runs this by hand. Every "expected result" MUST come from real code (cite it), never a guess.
-One guide per user-facing capability (or cohesive group). Replace <bracketed> text; delete these comments.
--->
-
-# E2E Test Guide — `<capability name>` (`<version>`)
-
-- **Capability:** `<what this feature does, one line>`
-- **Audience:** end user / operator
-- **Source of truth:** `<file:line, command, or entry point this guide was derived from>`
-- **Est. time:** `<minutes>`
-
-## Preconditions
-
-<Everything that must be true before starting. Be concrete.>
-
-- `<version>` installed and reporting correctly (`<how to check — the project's own version command, e.g.`<binary> --version`→ <version>`>)
-- `<required config / env / sample data / state>`
-- `<permissions or access needed>`
-
-## What you're verifying
-
-<Plain-language statement of the capability and what "working" means for it.>
-
----
-
-## Steps
-
-<!-- Each step: an unambiguous action, then the exact expected result derived from code. Mark PASS/FAIL. -->
-
-### Step 1 — `<action name>`
-
-**Do:**
-
-```bash
-<exact command / click path the user performs>
-```
-
-**Expected result:** `<precise, checkable outcome — exact output, file created, state change. Derived from <source citation>.>`
-
-**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`
-
-### Step 2 — `<action name>`
-
-**Do:**
-
-```text
-<action>
-```
-
-**Expected result:** `<...>` (source: `<file:line>`)
-
-**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`
-
-<!-- add steps as needed -->
-
----
-
-## Edge cases (optional but recommended)
-
-| Try this | Expected behavior | Source | Pass/Fail |
-|---|---|---|---|
-| `<bad input / boundary>` | `<how it should handle it>` | `<file:line>` | ☐ |
-
-## Cleanup
-
-<How to return to a clean state after testing (delete artifacts, reset config, etc.).>
-
-## Overall result
-
-☐ **PASS** — capability works as documented for `<version>`
-☐ **FAIL** — see failing step(s) above
-
-**Tester:** `<name>`  **Date:** `<date>`  **Build:** `<version / commit>`
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index ee19bd314..837bd3eec 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -220,8 +220,6 @@ sc-post-release-protocol/refs/golden-rule-evidence.md
 sc-post-release-protocol/refs/workstream-playbook.md
 sc-post-release-protocol/templates/post-release-manifest.json
 sc-post-release-protocol/templates/post-release-report.md
-sc-post-release-protocol/templates/sysop-test-guide.md
-sc-post-release-protocol/templates/user-test-guide.md
 sc-pr-submit-protocol/SKILL.md sc-pr-submit-protocol/refs/auggie-fallback.md
 sc-pr-submit-protocol/refs/augment-poll.md sc-pr-submit-protocol/refs/ci-poll.md
 sc-pr-submit-protocol/refs/conflict-intent.md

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
