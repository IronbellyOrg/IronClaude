294f63218f18007742965aa4632f3c1ce18c8f11
Review one task for spec compliance.

Task brief: ## Task 3: Take the diff baseline from the tag of a prior manifest

Depends on: Task 2

Covers design section 2.1 rows E5 and E6 in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`.

Replace the `- **Detect previous release tag**` bullet with the E5 text (the highest tag strictly below `<version>` among prior manifests that name a `tag`, compared as version numbers, else ground-up). Keep the label `Detect previous release tag` and the field name `previous_tag`. Apply the three E6 replacements in the mode-detection text: the search line, the ground-up condition and the additive condition, using the exact before and after wording of the E6 table.

Acceptance criteria:
- The line starting `- **Detect previous release tag**` contains `name a `tag``, `version numbers` and `ground-up`.
- SKILL.md contains neither `newest first` nor `under the repo's version scheme`, and the mode-detection text says `all three workstreams` for the ground-up mode and `names a tag below` for both modes as E6 specifies.
- The RUN header field `previous_tag` is still present and unchanged.

AC ids (task T3):
T3.AC1: The line starting `- **Detect previous release tag**` contains `name a `tag``, `version numbers` and `ground-up`.
T3.AC2: SKILL.md contains neither `newest first` nor `under the repo's version scheme`, and the mode-detection text says `all three workstreams` for the ground-up mode and `names a tag below` for both modes as E6 specifies.
T3.AC3: The RUN header field `previous_tag` is still present and unchanged.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 294f63218f18007742965aa4632f3c1ce18c8f11
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 8a32c8e67..d036512b3 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -73,7 +73,7 @@ Three design choices make this reliable rather than theatrical:
 - **STOP** if `<version>` resolves to no tag locally or on origin: say "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." If origin answered and lacks a tag that exists locally, STOP with "tag exists only locally"; if origin could not be reached and the tag is not local, STOP with "tag not found locally and origin could not be reached".
 - **WARN** (and record as a release-integrity finding) if the resolved tag is not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag — then continue, anchored to the tag.
 - **WARN** if the output-directory convention is ambiguous — confirm, else use the default and state where artifacts landed.
-- **Detect previous release tag** (for additive mode): `git tag --sort=-creatordate` and pick the highest tag strictly below `<version>` under the repo's version scheme. Record it; the diff uses `<prev_tag>..<this_tag>`.
+- **Detect previous release tag** (for additive mode): among prior manifests that name a `tag` (searched as in Wave 1), take the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field). Read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`. If none exists, there is no baseline and the run is ground-up.
 - **Locate release artifacts** for this version: PRD/TDD/spec under the discovered release directory (commonly `.dev/releases/current/<version>/` or `.dev/releases/complete/<version>/`), plus `CHANGELOG.md` and `RELEASES.md` if present. Release dirs may be **tag-fuzzy** — a dir named `v1.3` for tag `v1.3.0`, or `v1-MVP` for the first GA — and may all live under `current/` (no `complete/`). If no per-version dir maps to the tag, treat `CHANGELOG.md` + `RELEASES.md` (and the version's section within them) as the release-intent source rather than assuming there is none.
 
 **Golden-rule honesty discipline:** acknowledge up front (load `refs/golden-rule-evidence.md` once) that this protocol never fabricates coverage, expected results, or an e2e pass; a documented gap is a correct outcome.
@@ -94,11 +94,11 @@ Three design choices make this reliable rather than theatrical:
 
 ### Two run modes (auto-detect — do not ask)
 
-Detect the mode from whether a prior manifest exists for this repo. Search these locations, newest first:
+Detect the mode from whether a prior manifest exists for this repo. Search these locations; rank manifests by their tag, highest first, and skip any manifest that names no tag when choosing the baseline:
 `.dev/releases/**/post-release-manifest.json`, `docs/testing/**/post-release-manifest.json`, and any `post-release-manifest.json` under the discovered release directory.
 
-- **Ground-up (first run)** — no prior manifest found. Treat the whole external surface as needing a from-scratch pass across all five workstreams.
-- **Additive (subsequent runs)** — a prior manifest exists. Compute the delta between the previous release tag and this one and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure — how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest — is in `refs/additive-diff.md`.
+- **Ground-up (first run)** — no prior manifest names a tag below `<version>`. Treat the whole external surface as needing a from-scratch pass across all three workstreams.
+- **Additive (subsequent runs)** — a prior manifest names a tag below `<version>`. Compute the delta between that baseline tag and this one and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure — how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest — is in `refs/additive-diff.md`.
 
 State the detected mode and the evidence for it (found manifest path, or "none found → ground-up") in the report's header. When in genuine doubt, prefer ground-up for a workstream (a full pass is safe; a skipped delta is a silent gap).
 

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
