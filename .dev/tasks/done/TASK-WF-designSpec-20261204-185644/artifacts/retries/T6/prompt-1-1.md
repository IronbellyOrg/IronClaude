1d2336113e144dd7cd12cd18e2bc47b9a646a7ac
Review one task for spec compliance.

Task brief: 
## Task 6: State the route raise and the working-time paragraph in the estimate definitions

Edit `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` (the hashed definitions file; Task 13 regenerates the table after it):
- Line 33, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it." with "The `spec-route:` line depends on complexity. The accuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises that line to `brainstorm` in the same write, unless the line already says `brainstorm`, and keeps the worker's text on the line, because every Complex issue goes to brainstorm. It never writes `design`, and it leaves the line alone in every other case."
- Line 40, the `- spec-route:` row of the table becomes: ``| `- spec-route:` | accuracy worker | accuracy worker; the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` | same |``.
- Line 63 (Phases), replace "The `spec-route:` line stays as the accuracy worker wrote it." with "The `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm`, with the worker's text kept on the line, when it sets the `Complexity:` line to `complex` (see Summary lines)."
- Add a new paragraph at the end of the Phases section (after the paragraph at line 63), the working-hours paragraph (FR-010, document only): "The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When neither `--pipeline` nor `--prepare` is given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`." Write no class count, median or other dataset figure into the ref and do not change the headline line grammar.
- Do not touch the fenced `estimate_constants` block, the Definitions section or any other sentence.

Acceptance criteria:
- T6.AC1: `grep -c 'no step of the claim derives it again' src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints 0 and `grep -c 'stays as the accuracy worker wrote it' src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints 0.
- T6.AC2: The `- spec-route:` row reads as given above, and `grep -c 'only complex classes reach the floor' src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints 0.
- T6.AC3: The new paragraph holds no number other than 16 and no class, median or snapshot figure.
- T6.AC4: Until Task 13 runs, `uv run pytest tests/estimate/test_estimate_table.py -k shipped` and `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` in `tests/skills/test_issue_estimate_record.py` fail with a definitions hash mismatch; those failures are expected here and cleared in Task 13.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 1d2336113e144dd7cd12cd18e2bc47b9a646a7ac
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
index b0f8dc23f..c003f820e 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
@@ -30,14 +30,14 @@ Definition: time basis: standard allowance. The standard allowance is what a pro
 
 ## Summary lines
 
-The accuracy worker writes `issue-summary.md` from its template. The estimate job adds only the lines and the section that the table below gives to the lookup script. The lookup script is the only writer of these new lines, so one place enforces who owns each line. The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it.
+The accuracy worker writes `issue-summary.md` from its template. The estimate job adds only the lines and the section that the table below gives to the lookup script. The lookup script is the only writer of these new lines, so one place enforces who owns each line. The `spec-route:` line depends on complexity. The accuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises that line to `brainstorm` in the same write, unless the line already says `brainstorm`, and keeps the worker's text on the line, because every Complex issue goes to brainstorm. It never writes `design`, and it leaves the line alone in every other case.
 
 | Line | Phase 1 (shadow, before the switch) | Phase 2 (switch) | Phase 3 (adopted, live) |
 |---|---|---|---|
 | `- Type:` | accuracy worker | accuracy worker | accuracy worker |
 | `- Complexity:` | accuracy worker (today's rubric) | lookup script | lookup script |
 | `- Effort estimate: N hours` | accuracy worker (today's number) | lookup script, equal to `Total:` | lookup script: the class p50, else a coarser key, else `Total:` |
-| `- spec-route:` | accuracy worker | accuracy worker (no step derives it from the two lines above yet) | same |
+| `- spec-route:` | accuracy worker | accuracy worker; the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` | same |
 | `- Estimate basis:` | lookup script, not read by any rule | lookup script, not read by any rule | lookup script |
 | `## Effort breakdown` section (its heading says "worker estimate, not measured", and in phase 1 also that no rule uses it) | lookup script, written from the estimate agent's output | same, without the words about no rule using it | same |
 
@@ -60,7 +60,9 @@ The breakdown lines keep a fixed grammar so a test can parse them: `- <id> | <ki
 
 ## Phases
 
-Phase 3, adoption, is live from the adoption commit, which set the `phase` key to 3 and rebuilt the reference table with the adopted arm named in its header (`adopted_arm`). Phase 2, the switch, came first: Issue 772 merged on 3 Dec 2026, Clay's decisions of 3 Dec 2026 set the owner values and stand as his approval of the switch, and the before-and-after table of launch levels and chains is in the description of the pull request that carries the switch. Clay also decided on 3 Dec 2026 that no earlier estimator exists, so the class figure has nothing to beat: the acceptance rule of the proposal (its margin, confusion cap and minimum coverage) does not apply, no back-test gate is built, and adoption does not wait for prospective shadow records. A claim still computes, records and reports an estimate. The lookup script now writes the headline line `- Effort estimate: N hours` as the class p50, the median of active hours at the primary idle threshold, of the exact class when it reaches the floor, else of the coarser key (all issue types with the same structural word) when that reaches the floor, else as the breakdown `Total:`. When the headline falls back to the `Total:` after a class was looked up (no level reaches the floor, or the `adopted_arm` of the table header is null), the `Estimate basis:` line starts with `no adopted reference class: worker breakdown total`. When no class is looked up (no table, no subsystem registry, no predicted paths), the headline is the `Total:` and the basis keeps its own form. The `Complexity:` line is set as in phase 2: `complex` for a complex change, else `simple` when the `Total:` is at most `band_simple_medium_h` and `medium` above it. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`: both lines when the estimate job fails, and the `Complexity:` line when there is no structural word. The `spec-route:` line stays as the accuracy worker wrote it. The status document `estimator-status.md` in the evidence folder of the repository records these decisions and lists what is built and the owner values. The `phase` key of the constants block changed only in the switch commit, to 2, and in the adoption commit, to 3.
+Phase 3, adoption, is live from the adoption commit, which set the `phase` key to 3 and rebuilt the reference table with the adopted arm named in its header (`adopted_arm`). Phase 2, the switch, came first: Issue 772 merged on 3 Dec 2026, Clay's decisions of 3 Dec 2026 set the owner values and stand as his approval of the switch, and the before-and-after table of launch levels and chains is in the description of the pull request that carries the switch. Clay also decided on 3 Dec 2026 that no earlier estimator exists, so the class figure has nothing to beat: the acceptance rule of the proposal (its margin, confusion cap and minimum coverage) does not apply, no back-test gate is built, and adoption does not wait for prospective shadow records. A claim still computes, records and reports an estimate. The lookup script now writes the headline line `- Effort estimate: N hours` as the class p50, the median of active hours at the primary idle threshold, of the exact class when it reaches the floor, else of the coarser key (all issue types with the same structural word) when that reaches the floor, else as the breakdown `Total:`. When the headline falls back to the `Total:` after a class was looked up (no level reaches the floor, or the `adopted_arm` of the table header is null), the `Estimate basis:` line starts with `no adopted reference class: worker breakdown total`. When no class is looked up (no table, no subsystem registry, no predicted paths), the headline is the `Total:` and the basis keeps its own form. The `Complexity:` line is set as in phase 2: `complex` for a complex change, else `simple` when the `Total:` is at most `band_simple_medium_h` and `medium` above it. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`: both lines when the estimate job fails, and the `Complexity:` line when there is no structural word. The `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm`, with the worker's text kept on the line, when it sets the `Complexity:` line to `complex` (see Summary lines). The status document `estimator-status.md` in the evidence folder of the repository records these decisions and lists what is built and the owner values. The `phase` key of the constants block changed only in the switch commit, to 2, and in the adoption commit, to 3.
+
+The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When neither `--pipeline` nor `--prepare` is given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`.
 
 ## Shadow records
 


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep `estimate.md` over src, tests, docs; readers of the file): the task changes prose of `refs/estimate.md` only (the Summary lines paragraph, one table row, the Phases section, one new paragraph); the fenced constants block and every Definition line are untouched. Readers: estimate_lookup.py (reads the constants block and hashes the file minus that block), estimate_table.py (same hash), and tests in tests/skills and tests/estimate. Six of those test files (constants, status, protocol, lookup, filter, agent: 670 tests) ran green after the edit. Because the definitions hash changed, the shipped table refuses until Task 13: `test_shipped_table_matches_the_registry_and_the_definitions` and `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` fail now, as the plan predicts.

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
