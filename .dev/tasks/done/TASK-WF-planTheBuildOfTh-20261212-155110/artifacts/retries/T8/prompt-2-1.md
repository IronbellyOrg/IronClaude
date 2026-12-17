cd4c87a92506ece35949e18ea023cc8f943ab7b9
Review one task for spec compliance.

Task brief: ## Task 8: Remove workstreams D and E from the playbook

Depends on: Task 5

Covers design section 2.3 row E12 in `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md`.

Change `five` to `three` in the first lines, delete the two contents lines for D and E, change `(D)` to `(A)` in the line E12 names, and delete the blank line, the `---` line and the blank line before the D section together with the D and E sections, so the file ends after the C section.

Acceptance criteria:
- The playbook has no `Workstream D`, no `Workstream E`, no `(D)`, `(E)`, and no `test guide`; it ends with the end of the C section and no trailing separator line.
- The sections for A, B and C are unchanged except for the `five` to `three` and `(D)` to `(A)` edits.

AC ids (task T8):
T8.AC1: The playbook has no `Workstream D`, no `Workstream E`, no `(D)`, `(E)`, and no `test guide`; it ends with the end of the C section and no trailing separator line.
T8.AC2: The sections for A, B and C are unchanged except for the `five` to `three` and `(D)` to `(A)` edits.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: cd4c87a92506ece35949e18ea023cc8f943ab7b9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
index 7939ed196..88101dd6f 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
@@ -1,6 +1,6 @@
 # Per-Workstream Playbook
 
-Detailed procedure for each of the five workstreams. SKILL.md gives the summary; this file is what a workstream lead reads before scanning. Every workstream follows the same spine — **scan → consolidate → update → create → verify** — so the sections below only spell out what differs: what to scan, what "update" means, what counts as a gap, and what "done" requires.
+Detailed procedure for each of the three workstreams. SKILL.md gives the summary; this file is what a workstream lead reads before scanning. Every workstream follows the same spine — **scan → consolidate → update → create → verify** — so the sections below only spell out what differs: what to scan, what "update" means, what counts as a gap, and what "done" requires.
 
 ## Table of contents
 
@@ -9,8 +9,6 @@ Detailed procedure for each of the five workstreams. SKILL.md gives the summary;
 - [Workstream A — User documentation](#workstream-a--user-documentation)
 - [Workstream B — Technical documentation](#workstream-b--technical-documentation)
 - [Workstream C — Install & deploy (with real e2e)](#workstream-c)
-- [Workstream D — User-facing e2e human-test guides](#workstream-d--user-facing-e2e-human-test-guides)
-- [Workstream E — Sysop-facing e2e human-test guides](#workstream-e--sysop-facing-e2e-human-test-guides)
 
 ---
 
@@ -37,7 +35,7 @@ Run these at the start; treat hits as candidates, misses as findings. Hardcode n
 - **Install/deploy (C):** `deploy/**`, `install*.sh`, `setup*.sh`, `configs/**`, `config/**`, `systemd/**`, `Dockerfile*`, `docker-compose*`, `pyproject.toml`, `package.json`, `Cargo.toml`, `go.mod`, `charts/**`, `helm/**`, `.github/workflows/*deploy*`, `Makefile` (install/deploy/build targets), `update.sh`. **Stateful-service ops:** `migrations/**`, `*.sql`, `db/**`, `schema/**` — DB schema/migrations are part of the new-user deploy path and the upgrade runbook.
 - **E2E/VM target (C):** `docs/runbooks/*e2e*`, `docs/runbooks/*deploy*`, `docs/runbooks/*upgrade*`, `**/*vm-access*`, `**/*e2e*vm*`, plus a content grep for "throwaway vm", "deploy vm", "test host", "reference instance", access coordinates.
 - **Release (mode + delta):** `.dev/releases/**/post-release-manifest.json` (mode), `.dev/releases/{current,complete}/<version>/**` (PRD/TDD/spec — may be **tag-fuzzy**: `v1.3` for `v1.3.0`, `v1-MVP` for first GA; may all sit under `current/`), `CHANGELOG.md`, `RELEASES.md`. If no per-version dir maps to the tag, seed release intent from `CHANGELOG.md` + `RELEASES.md`.
-- **Feature-surface hint (D):** entry points commonly live under `cmd/**`, `bin/**`, `src/**/cli*`, or the package's console-script definitions — reach these when scanning the user-facing capability list, even though they aren't "docs".
+- **Feature-surface hint (A):** entry points commonly live under `cmd/**`, `bin/**`, `src/**/cli*`, or the package's console-script definitions — reach these when scanning the user-facing capability list, even though they aren't "docs".
 
 Audience classification when a doc could be A or B: **who is the reader and what do they do with it?** A user doc tells someone how to *use* the software; a technical doc tells someone how it's *built* or *operated internally*. When a single file mixes both (common in READMEs), treat the user-facing sections under A and the internals under B rather than forcing the whole file into one bucket.
 
@@ -108,27 +106,3 @@ Fix install scripts/config that the run proved broken or stale for `<version>` (
 A red result is a valid outcome. If the install can't reach green, report exactly where it failed with the transcript, and do not mark C complete. Never write "validated" without a real green transcript behind it. Scrub any secrets from the transcript before saving.
 
 **Done when.** The classified target reached a green install of `<version>` with a saved transcript, **or** the failure is honestly reported with evidence, **or** the class is no-install-surface and that's stated with a proposed quickstart.
-
----
-
-## Workstream D — User-facing e2e human-test guides
-
-**Scan.** Fan out scanners across the user-facing feature surface (CLI commands, public entry points, user flags, UI flows — whatever this software exposes). For each feature, extract from **real code**: its purpose, correct invocation, inputs, and expected behavior/output. Cite the source (file:line, the command's `--help`, the handler).
-
-**Consolidate.** Coverage matrix rows = every user-facing capability; column = "has a test guide." The gap list is every capability without one.
-
-**Create.** For each capability (or cohesive group), author a walkthrough using `templates/user-test-guide.md`: **preconditions → actions → expected result → pass/fail**, with expected results derived from the code you scanned — never guessed. These are documents a human runs by hand; make each step unambiguous and each expected result checkable.
-
-**Done when.** The set of guides covers the user-facing surface of `<version>` (matrix has no uncovered capability, or gaps are justified), and every expected result traces to real code.
-
----
-
-## Workstream E — Sysop-facing e2e human-test guides
-
-**Determine existence first.** Before authoring anything, scan for sysop/administrator-only capabilities: gated admin/debug/overlay/spawn/watch/maintenance features, privileged/hidden flags, operator-only commands, capabilities behind an admin role or env gate. Look for the gating mechanism in code (role checks, `--admin`/`--debug` flags, feature gates), not just naming.
-
-**If sysop capabilities exist:** author human-test guides for them with `templates/sysop-test-guide.md`, same rigor as D (preconditions incl. the privilege/gate, actions, expected result from real code, pass/fail).
-
-**If none exist:** state it explicitly — "No sysop-only surface found in `<version>`" — and record it in the manifest (`sysop_capabilities_found: false`). Do **not** invent admin coverage to appear thorough. An honest "none" is the correct deliverable.
-
-**Done when.** Either every discovered sysop capability has a guide, or the absence of a sysop surface is explicitly and truthfully recorded.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
index 602c0170b..88101dd6f 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
@@ -9,6 +9,7 @@ Detailed procedure for each of the three workstreams. SKILL.md gives the summary
 - [Workstream A — User documentation](#workstream-a--user-documentation)
 - [Workstream B — Technical documentation](#workstream-b--technical-documentation)
 - [Workstream C — Install & deploy (with real e2e)](#workstream-c)
+
 ---
 
 ## Shared spine

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T8.AC2 at=src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:11-12 anchor="delete the two contents lines for D and E" chk=amiss:n,false:n,harm:n,constraint:y family=toc-blank-line fix=restore one blank line between the C contents entry (line 11) and the --- line (line 12) covers="delete the two contents lines for D and E" first=start origin=new: the diff also removed the blank line that followed those two contents lines; the C entry now sits directly above ---; form only
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:11
src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:13
src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:27
src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:42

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
