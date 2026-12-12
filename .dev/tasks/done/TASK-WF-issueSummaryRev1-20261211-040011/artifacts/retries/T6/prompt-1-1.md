4eb2f4fed0979824958da876e3f6d3291b1a19c4
Review one task for spec compliance.

Task brief: ## Task 6: Update PROVENANCE.md for the two-item flow

Depends on: Task 5

Covers: REQ-1088005

Edit `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`. Row for lines 1-4 of the adopted file (near line 40): the description names two items, not three. Row for lines 6-8 (near line 41): the end of work is the issue, the worker's task and the pull request that links the issue (drop "the work report entry"). Row for the adopted `## 5. Apple Notes` section (near line 56): keep it as `dropped`, say that nothing replaces it, and say the owner dropped the entry step in issue 1088 on 2026-12-02 (the entry was never built, issues 795 and 720 were closed as not planned). Scope line near line 84: "the two settle steps (the issue and the task), the evidence read and the check"; keep "the never-as-worker entry" on that line (it is an unrelated use of the word). Change only the description cells: `test_provenance_has_one_labelled_row_for_each_row_of_the_adoption_tables` compares the first column (the line-range labels) of these rows with the rows of sections 2.1 and 2.2 of `docs/designs/sc-closeout.md`, so no label may change. Copy to `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`.

Acceptance criteria:
- A search of the file for `report entry`, `three items` and `report-entry` finds nothing, and the only `entry` hits are the one sentence that records the owner's decision to drop the step and the unrelated "never-as-worker entry" on the scope line (the same in the plugin copy).
- The Apple Notes row still has the status word `dropped`, so every adopted-file row keeps one of `kept as is`, `changed` or `dropped` (a test in `tests/skills/test_closeout_protocol.py` counts them).
- `cmp` of the `src` and `plugins` copies prints nothing.

AC ids (source order):
T6.AC1: A search of the file for `report entry`, `three items` and `report-entry` finds nothing, and the only `entry` hits are the one sentence that records the owner's decision to drop the step and the unrelated "never-as-worker entry" on the scope line (the same in the plugin copy).
T6.AC2: The Apple Notes row still has the status word `dropped`, so every adopted-file row keeps one of `kept as is`, `changed` or `dropped` (a test in `tests/skills/test_closeout_protocol.py` counts them).
T6.AC3: `cmp` of the `src` and `plugins` copies prints nothing.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 4eb2f4fed0979824958da876e3f6d3291b1a19c4
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md b/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
index f3e4263a9..acc91577f 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
@@ -37,8 +37,8 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 
 | Lines | Upstream element | Label | What happens here, and why |
 |---|---|---|---|
-| 1-4 | Frontmatter: `name: closeout`; description; "Never silently walk away from In Progress" | changed | The name is `sc:closeout-protocol` and an `allowed-tools` line is added. The description names the three items. The last sentence becomes "Never leave an item silently in progress", because "In Progress" is a Linear status and this setup has no board. |
-| 6-8 | Title "Closeout (Universal)" and the opening paragraph | changed | Same idea with these surfaces: the end of work is the issue, the work report entry, the worker's task and the pull request that links the issue. |
+| 1-4 | Frontmatter: `name: closeout`; description; "Never silently walk away from In Progress" | changed | The name is `sc:closeout-protocol` and an `allowed-tools` line is added. The description names the two items. The last sentence becomes "Never leave an item silently in progress", because "In Progress" is a Linear status and this setup has no board. |
+| 6-8 | Title "Closeout (Universal)" and the opening paragraph | changed | Same idea with these surfaces: the end of work is the issue, the worker's task and the pull request that links the issue. |
 | 10-12 | `## 1. Truth check`, first bullet: merged to `main`? no commit ancestry after a squash merge; use pull request state, then a three-dot diff | changed | The rule is kept (no ancestry after a squash, state first, then a three-dot diff). The text changes: the branch name `main` becomes the pull request's base branch. |
 | 14-19 | Code block: MCP pull request listing, fetch, three-dot diff, helper `branch-landed.sh [repo] [branch]` | changed | A pull request view by number replaces the MCP tool; the fetch stays; the three-dot diff uses the base the pull request names and the head GitHub kept at `refs/pull/<N>/head`, because a person who runs this has no lane whose `HEAD` is the branch; the helper takes `<PR>`. |
 | 21 | Two-dot diff on a stale lane is "actively misleading"; ancestry is correct only for "does this exact SHA exist on live/main" | changed | The two-dot warning is kept as is and is a Will Not Do. The ancestry exception is dropped: this version writes no deploy claim, so nothing needs it. |
@@ -53,7 +53,7 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 | 42-44 | `## 3. The PR`: the body names the issue; branch name `<seat>/<id>-<slug>`; say which keyword you used | changed | The body link is checked and printed; the note and the result say which kind it was. The branch naming rule is dropped. |
 | 46 | Pull request writes only through `git-relay` and its MCP tools; a personal `gh` credential is not the route | dropped | The opposite holds here: every write is a `gh` call that names `--repo <R>`, as the fork rule requires. |
 | 48-58 | `## 4. Zulip` | dropped | No Zulip. Notices to ClickUp are not part of this skill. |
-| 60-62 | `## 5. Apple Notes` | dropped | The work report entry takes its place as its own item. That item is new: neither of Jay Wedgeworth's files has it. |
+| 60-62 | `## 5. Apple Notes` | dropped | Nothing replaces it: the owner dropped the entry step in issue 1088 on 2026-12-02, and the entry was never built (issues 795 and 720 were closed as not planned). |
 | 64-68 | `## 6. Mac local processes` | dropped | No such inventory. |
 | 70-79 | `## 7. Retire the lane` | dropped | The orchestrator leaves the worktree in place and never removes one. Not asked for in the issue. |
 | 81-83 | `## 8. Default-off features` | dropped | No enablement backlog. |
@@ -81,7 +81,7 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 
 ## 4. What this version adds
 
-Only what the issue asks for: `scripts/settle.sh` (the three settle steps, the evidence read and the check), the templates, the refs, `scripts/deny-names.txt`, the done-check by a model's judgment, the command file, the never-as-worker entry, the registration edits and the tests.
+Only what the issue asks for: `scripts/settle.sh` (the two settle steps (the issue and the task), the evidence read and the check), the templates, the refs, `scripts/deny-names.txt`, the done-check by a model's judgment, the command file, the never-as-worker entry, the registration edits and the tests.
 
 ## 5. Drift review
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md b/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
index f3e4263a9..acc91577f 100644
--- a/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
+++ b/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
@@ -37,8 +37,8 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 
 | Lines | Upstream element | Label | What happens here, and why |
 |---|---|---|---|
-| 1-4 | Frontmatter: `name: closeout`; description; "Never silently walk away from In Progress" | changed | The name is `sc:closeout-protocol` and an `allowed-tools` line is added. The description names the three items. The last sentence becomes "Never leave an item silently in progress", because "In Progress" is a Linear status and this setup has no board. |
-| 6-8 | Title "Closeout (Universal)" and the opening paragraph | changed | Same idea with these surfaces: the end of work is the issue, the work report entry, the worker's task and the pull request that links the issue. |
+| 1-4 | Frontmatter: `name: closeout`; description; "Never silently walk away from In Progress" | changed | The name is `sc:closeout-protocol` and an `allowed-tools` line is added. The description names the two items. The last sentence becomes "Never leave an item silently in progress", because "In Progress" is a Linear status and this setup has no board. |
+| 6-8 | Title "Closeout (Universal)" and the opening paragraph | changed | Same idea with these surfaces: the end of work is the issue, the worker's task and the pull request that links the issue. |
 | 10-12 | `## 1. Truth check`, first bullet: merged to `main`? no commit ancestry after a squash merge; use pull request state, then a three-dot diff | changed | The rule is kept (no ancestry after a squash, state first, then a three-dot diff). The text changes: the branch name `main` becomes the pull request's base branch. |
 | 14-19 | Code block: MCP pull request listing, fetch, three-dot diff, helper `branch-landed.sh [repo] [branch]` | changed | A pull request view by number replaces the MCP tool; the fetch stays; the three-dot diff uses the base the pull request names and the head GitHub kept at `refs/pull/<N>/head`, because a person who runs this has no lane whose `HEAD` is the branch; the helper takes `<PR>`. |
 | 21 | Two-dot diff on a stale lane is "actively misleading"; ancestry is correct only for "does this exact SHA exist on live/main" | changed | The two-dot warning is kept as is and is a Will Not Do. The ancestry exception is dropped: this version writes no deploy claim, so nothing needs it. |
@@ -53,7 +53,7 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 | 42-44 | `## 3. The PR`: the body names the issue; branch name `<seat>/<id>-<slug>`; say which keyword you used | changed | The body link is checked and printed; the note and the result say which kind it was. The branch naming rule is dropped. |
 | 46 | Pull request writes only through `git-relay` and its MCP tools; a personal `gh` credential is not the route | dropped | The opposite holds here: every write is a `gh` call that names `--repo <R>`, as the fork rule requires. |
 | 48-58 | `## 4. Zulip` | dropped | No Zulip. Notices to ClickUp are not part of this skill. |
-| 60-62 | `## 5. Apple Notes` | dropped | The work report entry takes its place as its own item. That item is new: neither of Jay Wedgeworth's files has it. |
+| 60-62 | `## 5. Apple Notes` | dropped | Nothing replaces it: the owner dropped the entry step in issue 1088 on 2026-12-02, and the entry was never built (issues 795 and 720 were closed as not planned). |
 | 64-68 | `## 6. Mac local processes` | dropped | No such inventory. |
 | 70-79 | `## 7. Retire the lane` | dropped | The orchestrator leaves the worktree in place and never removes one. Not asked for in the issue. |
 | 81-83 | `## 8. Default-off features` | dropped | No enablement backlog. |
@@ -81,7 +81,7 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 
 ## 4. What this version adds
 
-Only what the issue asks for: `scripts/settle.sh` (the three settle steps, the evidence read and the check), the templates, the refs, `scripts/deny-names.txt`, the done-check by a model's judgment, the command file, the never-as-worker entry, the registration edits and the tests.
+Only what the issue asks for: `scripts/settle.sh` (the two settle steps (the issue and the task), the evidence read and the check), the templates, the refs, `scripts/deny-names.txt`, the done-check by a model's judgment, the command file, the never-as-worker entry, the registration edits and the tests.
 
 ## 5. Drift review
 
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
