c1b303e59a5b0c60806439f7d0c277cb8891e5fa
Review one task for spec compliance.

Task brief: ## Task 5: Delete workstreams D and E from SKILL.md

Depends on: Task 4

Covers design section 2.2 (row E8, all rows of its table) in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, and the sweep of section 3.

Apply every row of the E8 table by its text: `five workstreams` to `three workstreams`, delete both bullets for D and E, the counts and ranges (write `A-C` and `A to C` with plain hyphens), `A/B/C/D/E` to `A/B/C`, `while D is a full tasklist` to `while C is a full tasklist`, delete the two paragraphs for D and E and the blank line after each, drop the `(D)` and `(E)` items from the two output lists, replace the output-location bullet with the E8 text, delete the `"D":{...},"E":{...}` part of the `workstream_results` example, fix the per-workstream header text, and change `(no deploy assets, no sysop surface)` to `(no deploy assets)`.

Acceptance criteria:
- None of the tier-one patterns of design section 3 matches SKILL.md: `\bfive[ -]workstreams?\b`, `A/B/C/D/E`, `[Ww]orkstreams? [DE]\b`, `\([DE]\)`, `\bwhile D\b`, `\brelease gate\b`, `"[DE]":\{`, `\b[DE]_(?:user|sysop)_e2e_guides\b`, and the range pattern for A to E (with a hyphen, en dash or arrow).
- None of the tier-two patterns matches SKILL.md: `[Tt]est guides?`, `[Ss]ysop[- ](?:guides?|surface|facing|only)`, `\bA/D\b`, `and/or E`, `\bupdate guide\b`. The word `sysop` alone stays where it is an audience word.
- No double blank line is left where the D and E paragraphs were removed, and the RESULT header example is valid JSON-like text with keys A, B and C only.

AC ids (task T5):
T5.AC1: None of the tier-one patterns of design section 3 matches SKILL.md: `\bfive[ -]workstreams?\b`, `A/B/C/D/E`, `[Ww]orkstreams? [DE]\b`, `\([DE]\)`, `\bwhile D\b`, `\brelease gate\b`, `"[DE]":\{`, `\b[DE]_(?:user|sysop)_e2e_guides\b`, and the range pattern for A to E (with a hyphen, en dash or arrow).
T5.AC2: None of the tier-two patterns matches SKILL.md: `[Tt]est guides?`, `[Ss]ysop[- ](?:guides?|surface|facing|only)`, `\bA/D\b`, `and/or E`, `\bupdate guide\b`. The word `sysop` alone stays where it is an audience word.
T5.AC3: No double blank line is left where the D and E paragraphs were removed, and the RESULT header example is valid JSON-like text with keys A, B and C only.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: c1b303e59a5b0c60806439f7d0c277cb8891e5fa
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 11e75677a..6e4e19431 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -40,13 +40,11 @@ Do NOT invoke this skill directly. Use the `/sc:post-release` command.
 
 The release step tags the version and merges the release back into the default branch. This protocol is the **follow-through**: it brings the release's *external surface* — everything a user, operator, or sysop touches — into agreement with what actually shipped, and creates whatever is missing.
 
-Concretely it drives five workstreams:
+Concretely it drives three workstreams:
 
 - **A — User documentation**: docs for end users and operators.
 - **B — Technical documentation**: docs for implementers and engineers.
 - **C — Install & deploy scripts**: the path a brand-new user follows to get the version running, *proven by a real end-to-end run*.
-- **D — User-facing e2e human-test guides**: step-by-step walkthroughs so a human can hand-verify every user capability.
-- **E — Sysop-facing e2e human-test guides**: the same, for admin/operator-only capabilities (only if any exist).
 
 Each workstream **scans** the real code and release, **updates** what exists, **detects** what's missing, and **creates** the gaps — then records what it did in a manifest so the *next* release only has to touch the delta.
 
@@ -135,7 +133,7 @@ The install surface is classified into one of four classes, **decided from disco
 
 Record the chosen class and the evidence in the manifest and report.
 
-**Output:** discovery-glob coverage across A/B/C/D/E surfaces + the classified install-surface class.
+**Output:** discovery-glob coverage across A/B/C surfaces + the classified install-surface class.
 
 **Exit criteria:** the four install-surface classes have been considered and one chosen with stated evidence; every surface either located or honestly recorded as absent.
 
@@ -156,9 +154,9 @@ For **each** workstream, first weigh complexity and risk, then pick the lightest
   3. **Execute** — run the worklist through the project's task-execution loop, or directly if it has none.
   4. **Verify** — run a reflection/verification gate (the project's, if it ships one) over the produced/edited files against the coverage plan before declaring the workstream done.
 
-Prefer parallel fan-out for the scanning phase in both paths; consolidate to a single coverage matrix + gap list before any file is written. The judgment of one-shot vs. decompose is per workstream — B might be one-shot while D is a full tasklist.
+Prefer parallel fan-out for the scanning phase in both paths; consolidate to a single coverage matrix + gap list before any file is written. The judgment of one-shot vs. decompose is per workstream — B might be one-shot while C is a full tasklist.
 
-**Portability — these reuse hooks are optional.** A task-decomposition tool, a task-execution loop, and a reflection/verification gate are conveniences some projects ship, not requirements. In a repo that has none of them, do **not** fabricate or hard-depend on them: fall back to a direct `scan → consolidate → write` pass with your own inline verification (re-read created/edited files against the coverage plan and the code), and note in the report that the heavier tooling wasn't available. The five-workstream logic, discovery, mode detection, and the manifest are fully portable on their own.
+**Portability — these reuse hooks are optional.** A task-decomposition tool, a task-execution loop, and a reflection/verification gate are conveniences some projects ship, not requirements. In a repo that has none of them, do **not** fabricate or hard-depend on them: fall back to a direct `scan → consolidate → write` pass with your own inline verification (re-read created/edited files against the coverage plan and the code), and note in the report that the heavier tooling wasn't available. The three-workstream logic, discovery, mode detection, and the manifest are fully portable on their own.
 
 ### Fan-out / agent-team pattern
 
@@ -168,7 +166,7 @@ Every workstream uses the same team shape, described fully in `refs/fan-out-patt
 2. **Consolidator** — dedups the scanner inventories into one coverage matrix (feature × doc/guide/script) and an explicit gap list. This is the gate: nothing gets created until the plan is consolidated.
 3. **Writers/creators** — each takes a consolidated, approved item and updates or creates one artifact. For large/creation-heavy workstreams, route the writers through an itemized tasklist + execution loop (the project's, if it has one) rather than free-handing them.
 
-**Output:** a five-workstream (A–E) plan + a consolidated coverage matrix + an explicit gap list.
+**Output:** a three-workstream (A-C) plan + a consolidated coverage matrix + an explicit gap list.
 
 **Exit criteria:** the per-workstream one-shot-vs-decompose decisions are made, scanners have fanned out read-only, and the consolidator has produced a single coverage matrix + gap list that gates all file creation.
 
@@ -178,7 +176,7 @@ Every workstream uses the same team shape, described fully in `refs/fan-out-patt
 
 **Entry criteria:** consolidated coverage matrix + gap list from Wave 3.
 
-### The five workstreams
+### The three workstreams
 
 Each follows the same shape — **scan → consolidate (coverage matrix + gap list) → update existing → create missing → verify**. Full per-workstream playbooks (scanner partitions, what "update" means, what counts as a gap, acceptance) are in `refs/workstream-playbook.md`. Summaries:
 
@@ -188,15 +186,11 @@ Each follows the same shape — **scan → consolidate (coverage matrix + gap li
 
 **C — Install & deploy scripts (with real e2e validation).** Scan every install/deploy asset and make the new-user setup for `<version>` correct and easy. This workstream is only "done" when the install path has been **run to green on a real target** and the transcript captured as evidence. The target depends on the repo's install surface — this is the **discover-and-adapt** part, detailed in `refs/workstream-playbook.md#workstream-c`. The four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`) were classified in Wave 2. A script that hasn't been run to green is not "done." If it fails, report the failure with the transcript — that's a valid, valuable outcome.
 
-**D — User-facing e2e human-test guides.** Scan every user-facing functional feature to learn its purpose, correct usage, and expected behavior *from the code*, then author walkthrough documents that take a human tester through each capability: **preconditions → actions → expected result → pass/fail**. These are authored guides for a person to run by hand, not automated tests. Expected results come from real code, never guesses. One guide per capability (or cohesive capability group); together they must cover the user-facing surface. Use `templates/user-test-guide.md`.
-
-**E — Sysop-facing e2e human-test guides.** First **determine whether sysop-only capabilities even exist** — gated admin/debug/overlay/spawn/watch/maintenance features, privileged flags, operator-only commands. If they do, author matching human-test guides with `templates/sysop-test-guide.md`. If they don't, **say so explicitly** — "no sysop-only surface found in `<version>`" is the correct deliverable; do not invent coverage to look thorough.
-
 ### Workstream C e2e — run to green
 
 Run the install path to green on the classified target (from Wave 2); capture the transcript. Honestly report a red result — a real install failure with the failure point + transcript is a valid outcome, never mark C done on a failed or un-attempted install.
 
-**Output:** updated + newly-created user docs (A), technical docs (B), install/deploy scripts (C), user-facing test guides (D), sysop-facing test guides (E); Workstream C real-install e2e evidence captured (or an honest RED account).
+**Output:** updated + newly-created user docs (A), technical docs (B), install/deploy scripts (C); Workstream C real-install e2e evidence captured (or an honest RED account).
 
 **Exit criteria:** each workstream's existing artifacts updated, gaps created, Workstream C e2e run to green (or honestly RED), per-workstream verification gate passed.
 
@@ -219,10 +213,10 @@ Keep only the ref(s) for the current phase in context (progressive disclosure /
 
 ### Outputs & artifacts
 
-- Updated + newly-created **user docs (A)**, **technical docs (B)**, **install/deploy scripts (C)**, **user-facing test guides (D)**, **sysop-facing test guides (E)**.
+- Updated + newly-created **user docs (A)**, **technical docs (B)**, **install/deploy scripts (C)**.
 - **`post-release-report.md`** — the per-run summary. For each workstream: what was scanned, what was updated, what gaps were found, what was created, and — for C — the full e2e validation transcript (or an honest account of why it couldn't run to green). Use `templates/post-release-report.md`.
 - **`post-release-manifest.json`** — the machine-readable record the *next* run diffs against: version, tag, previous tag, run mode, install-surface class, per-workstream files touched/created, feature inventory, and coverage checklist. Use `templates/post-release-manifest.json`.
-- **Test guides** land in a discoverable location — default `docs/testing/<version>/` (fall back to `.dev/releases/current/<version>/test-guides/` if the repo keeps release artifacts under `.dev/`). Put the report + manifest alongside them (or under the release directory) so the pair travels together.
+- **The report and manifest** land in a discoverable location, default `docs/testing/<version>/` (fall back to `.dev/releases/current/<version>/` if the repo keeps release artifacts under `.dev/`) so the pair travels together.
 
 Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went.
 
@@ -271,7 +265,7 @@ run_mode: {{ground-up|additive}}
 install_surface_class: {{vm-e2e|local-deploy|package|no-install-surface}}
 report_path: {{abs-path}}
 manifest_path: {{abs-path}}
-workstream_results: {{"A":{"updated":N,"created":N,"gaps":N,"verified":bool},"B":{...},"C":{...},"D":{...},"E":{...}}}
+workstream_results: {{"A":{"updated":N,"created":N,"gaps":N,"verified":bool},"B":{...},"C":{...}}}
 c_e2e_result: {{green|red|carried-forward|not-applicable}}
 gap_list: {{[{workstream,gap,evidence,remedy},...]}}
 duration_sec: {{N}}
@@ -293,7 +287,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | `install_surface_class` | string | `vm-e2e`, `local-deploy`, `package`, or `no-install-surface` |
 | `report_path` | string | path to `post-release-report.md` |
 | `manifest_path` | string | path to `post-release-manifest.json` |
-| `workstream_results` | map | per-workstream A–E: `{updated, created, gaps, verified}` |
+| `workstream_results` | map | per-workstream A-C: `{updated, created, gaps, verified}` |
 | `c_e2e_result` | string | `green`, `red`, `carried-forward`, or `not-applicable` (+ transcript path) |
 | `gap_list` | list | honest gaps across all workstreams (each: workstream, gap, evidence, remedy) |
 
@@ -304,7 +298,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | No `<version>` argument | STOP with a clear message | none |
 | `<version>` not tagged | STOP (no tag locally or on origin); run it after the release step | none |
 | Tag not an ancestor of mainline / tree version disagrees | WARN, record as a release-integrity finding, continue anchored to the tag | report the defect |
-| A discovery surface is absent (no deploy assets, no sysop surface) | Record as a finding; propose the artifact where useful | honest "none", never fabricate |
+| A discovery surface is absent (no deploy assets) | Record as a finding; propose the artifact where useful | honest "none", never fabricate |
 | Workstream C e2e cannot reach green | Report RED with the failure point + transcript; do NOT mark C done | valid honest outcome |
 | A fan-out scanner/subagent fails | Retry once, then proceed with the remaining scanners; note reduced coverage | narrow the partition |
 | No task-decomposition / reflection tooling in this repo | Fall back to a direct scan→consolidate→write with an inline verification pass | note the reduced rigor |
@@ -320,8 +314,8 @@ On completion, report these fields (and emit the RESULT header above) for a call
 
 1. **Wave 0 — Resolve inputs** — validate `<version>`/tag; detect previous tag; locate release artifacts.
 2. **Wave 1 — Detect mode** — ground-up vs additive (manifest search); state the evidence.
-3. **Wave 2 — Discover surfaces** — generic globs for A/B/C/D/E targets; classify the install surface (C).
-4. **Wave 3 — Per workstream A→E** — decide one-shot vs decompose; fan out scanners; consolidate to coverage matrix + gap list.
+3. **Wave 2 — Discover surfaces** — generic globs for A/B/C targets; classify the install surface (C).
+4. **Wave 3 — Per workstream A to C** — decide one-shot vs decompose; fan out scanners; consolidate to coverage matrix + gap list.
 5. **Wave 4 — Update/create + Workstream C e2e** — update existing; create gaps (via the project's tasklist tooling when heavy); run Workstream C e2e to green; run the reflection/verification gate.
 6. **Wave 5 — Assemble + present** — write `post-release-report.md` and `post-release-manifest.json`; emit RUN/RESULT headers; summarize per-workstream results, the coverage matrix, the honest gap list, and where every artifact landed. Offer the commit/PR as a next step (see guardrails).
 
@@ -331,7 +325,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 
 **Will:**
 
-- Scan the real code **at the release tag**, fan out read-only scanners, consolidate a coverage matrix + gap list, then update/create the external-surface artifacts (A–E).
+- Scan the real code **at the release tag**, fan out read-only scanners, consolidate a coverage matrix + gap list, then update/create the external-surface artifacts (A to C).
 - Run the new-user install/deploy path to green on the classified target and capture the transcript as evidence.
 - Report gaps, stale docs, and RED installs honestly, and write a manifest that makes the next release additive.
 

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 5611638af..6e4e19431 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -45,6 +45,7 @@ Concretely it drives three workstreams:
 - **A — User documentation**: docs for end users and operators.
 - **B — Technical documentation**: docs for implementers and engineers.
 - **C — Install & deploy scripts**: the path a brand-new user follows to get the version running, *proven by a real end-to-end run*.
+
 Each workstream **scans** the real code and release, **updates** what exists, **detects** what's missing, and **creates** the gaps — then records what it did in a manifest so the *next* release only has to touch the delta.
 
 ### Why this protocol exists (and why it works the way it does)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-post-release-protocol/SKILL.md:47 anchor="delete both bullets for D and E" chk=amiss:n,false:n,harm:n,constraint:y family=blank-line-after-bullets fix=reinsert one blank line between the C bullet (line 47) and "Each workstream **scans**" (line 48) covers="delete both bullets for D and E" first=start origin=new: the diff deleted the blank line that followed the E bullet; line 48 now sits directly under the C bullet and renders as a continuation of it (form-level defect)
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-post-release-protocol/SKILL.md:47
src/superclaude/skills/sc-post-release-protocol/SKILL.md:49
src/superclaude/skills/sc-post-release-protocol/SKILL.md:227
src/superclaude/skills/sc-post-release-protocol/SKILL.md:231
src/superclaude/skills/sc-post-release-protocol/SKILL.md:347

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
