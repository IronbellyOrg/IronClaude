0a8b9fdadc25ad71cd38526508031774892c03cc
Review one task for spec compliance.

Task brief: ## Task 4: Remove two false sentences from DV15 of the design page (B-2)

`docs/designs/sc-iteration-plan.md` line 77 (DV15, the list of places where the code differs from the requirements) says "the `person` ruling (`ruling add` checks only that the person is active; its candidate check never runs)" and "the code reads the picked-up mark from `ongoing.tsv` only, not from the picked-up column of `live/plan-facts.tsv`". Both are false: `ruling add` runs the candidate check (`rulings._check_value` through `selection.writer_candidates`), and `selection.load_inputs` reads the picked-up mark of every row of `live/plan-facts.tsv`. Remove the whole person-ruling item (the text from `the `person` ruling (` to its closing parenthesis and the semicolon that separates it from the next item), and change the picked-up clause to say that a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers and the one of `ongoing.tsv` for the rest. Change nothing else on the page: the other items of DV15, among them work-map checks 13 and 14, stay as they are.

Add a test to `tests/skills/test_iteration_plan_protocol.py` (it already holds `REPO_ROOT`): the page `docs/designs/sc-iteration-plan.md` no longer contains "its candidate check never runs" nor "from `ongoing.tsv` only", and the DV15 item holds the new picked-up wording. Reproduce first on the old text and record the failure.

Acceptance criteria:
- `docs/designs/sc-iteration-plan.md` line 77 has no person-ruling item and says that a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers and the one of `ongoing.tsv` for the rest; the rest of the page is unchanged (`git diff` of the page shows only line 77).
- The new test fails on the old text and passes after the change; the tests of `tests/skills/test_iteration_plan_protocol.py` still pass.

AC ids: T4.AC1, T4.AC2
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it, except a paired control: it is the one kind of new test that passes before and after the change, and the task's report names it as such. Tests live in `tests/skills/iteration_plan/` and `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: 0a8b9fdadc25ad71cd38526508031774892c03cc
Diff against the start snapshot: diff --git a/docs/designs/sc-iteration-plan.md b/docs/designs/sc-iteration-plan.md
index 5ec40d3bb..ef14cd32e 100644
--- a/docs/designs/sc-iteration-plan.md
+++ b/docs/designs/sc-iteration-plan.md
@@ -74,7 +74,7 @@ The merged requirements came from a debate between three drafts. This design che
 - **DV12. Reuse review items 3 to 7 (D25).** REQ 7.5 (`carryover` also reads `/sc:closeout`'s not-done note), 7.7 (`check handoffs` also runs `superclaude review fixcheck`), 7.8 (the `blocked-by` call is the one of `/sc:issue --create` step 6a), 8.2 (`message.md` gains the `superclaude issue-watch once --dry-run` line; the approval brief's first line states the reviewer-model choice) and 12.1 (two drift tests widen or are added) gain these steps. They add to REQ; no REQ rule is reversed.
 - **DV13. Never overwrite a value that is already set (D27).** REQ 7.8 writes the desired value over the value observed at plan time, and REQ 6.7 and 6.9 plan `assignee-remove` rows by themselves (reason `reassign` for every other configured assignee of a story, reason `left` for every open issue still assigned to a `left` login), which the approver can drop with an `assignee-keep` ruling (REQ 7.9); REQ 7.6 (MAP-12) and 10.2 follow. The owner ruled on 11 December 2026, relayed by the general IronFlow session, that the skill never overwrites a value already set, because `/sc:issue --prepare` or a person may have set it. So a row is planned only for a piece that is not set yet (for the Status, empty or `Backlog`; for the assignee, nobody assigned once the approver's ruled removals are made; for the board add and the trigger label, missing); a set value equal to the plan gets a re-read row that `apply` reads again and journals `already-correct` (or `drift` when it changed), never written; a set value that differs gets a `left-alone` row that is never written, is listed, and holds `Approved` back when the watcher needs that piece (section 11.1). `assignee-remove` becomes ruling-only: a new approver ruling kind, `assignee-remove` (section 7.1), is the only source of such a row; `assignee-keep` has nothing left to drop and is retired; and MAP-12 reads: every other assignee of a story stays unless an approved `assignee-remove` ruling names it, and the story file carries the claim's start check while it stays. REQ's rule for a value that changed after planning (`drift`, listed, never overwritten) is unchanged, and REQ 1.2's Will bullet reads "write only the approved board fields and release pieces, never over a value already set".
 - **DV14. No size limit.** The requirements file's line limits for the command and for `SKILL.md` (`merged-requirements.md:35-36`, and its question 12 at `:1132-1136`) are void; the coordinator's correction of 14 Dec 2026 is the source. The requirements file stays as written; the design wins (DV15).
-- **DV15. The code is what runs; the refs state no rule tables.** Where the requirements file and the code differ, the code is what runs, a ref says only what the session does and says, and the difference is recorded here and never in a ref: selection rule 4 (the code also leaves the target Iteration alone; the requirements name only the ending one); rule 7 (a compound condition over assignees, authors of pull requests that close or name the issue, and branch-name prefixes; and the code reads the picked-up mark from `ongoing.tsv` only, not from the picked-up column of `live/plan-facts.tsv`); rule 9 (the code also gives `stale` for a card whose still-relevant word is stale); rule 10 (the code also gives `hold` for a card whose iteration-fit is hold); rule 13 (written in the code as the answer `issue-owner-decides`); work-map check 12 (changed when `assignee-keep` was retired by D27); checks 25 and 26 (not in the requirements table); the lane order (`workmap.py:103-113` starts with the card's `priority-proposal`, while the requirements say Priority is read live from the organization field; traced in the I-2b build: the card value is a word (Urgent, High, Medium or Low) that the card worker proposes beside `priority-change` and `priority-evidence`; no script copies the live Priority field into it, and a search of the scripts and templates for the word finds only the card fields, the lane sort and the plan record). Found when every ref was read line by line against the code (I-2c, `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md`), each recorded here and never silently: work-map check 8 (the code looks only for the dependent story in section 4 or 5 of `PLAN.md`, and for both issues of an overlap in section 7); work-map checks 13 and 14 (they do not test the light profile's `shared-scope` exclusion); `E-ITER-CYCLE` (raised at wave 3 only; a lane cycle at wave 7 fails `build map` with the message `<person>: a cycle among <keys>` and no code); `E-ITER-ROUTE-MISSING` (raised nowhere in this build); `E-ITER-USAGE` (a usage error was a stop with no code; the driver raises this code, exit 2, which makes 38 codes); `status --final` (it releases the run lock and every verb that works on the plan needs the lock, so a closed run cannot be resumed or taken over, while the requirements and the refresh text say a run needing fresh facts is resumed); the `person` ruling (`ruling add` checks only that the person is active; its candidate check never runs); the review ledger's accepted-at-cap line (`record_acceptance` has no caller, so nothing writes it to `record.md`); the light-profile ceiling (no end check tests it); and the verb line (a built verb that has a run prints `dir=<absolute path>`, which the design did not list). Whether the requirements or the code is what the approver intended is for the design's owner to confirm.
+- **DV15. The code is what runs; the refs state no rule tables.** Where the requirements file and the code differ, the code is what runs, a ref says only what the session does and says, and the difference is recorded here and never in a ref: selection rule 4 (the code also leaves the target Iteration alone; the requirements name only the ending one); rule 7 (a compound condition over assignees, authors of pull requests that close or name the issue, and branch-name prefixes; and a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers, and the one of `ongoing.tsv` for the rest); rule 9 (the code also gives `stale` for a card whose still-relevant word is stale); rule 10 (the code also gives `hold` for a card whose iteration-fit is hold); rule 13 (written in the code as the answer `issue-owner-decides`); work-map check 12 (changed when `assignee-keep` was retired by D27); checks 25 and 26 (not in the requirements table); the lane order (`workmap.py:103-113` starts with the card's `priority-proposal`, while the requirements say Priority is read live from the organization field; traced in the I-2b build: the card value is a word (Urgent, High, Medium or Low) that the card worker proposes beside `priority-change` and `priority-evidence`; no script copies the live Priority field into it, and a search of the scripts and templates for the word finds only the card fields, the lane sort and the plan record). Found when every ref was read line by line against the code (I-2c, `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md`), each recorded here and never silently: work-map check 8 (the code looks only for the dependent story in section 4 or 5 of `PLAN.md`, and for both issues of an overlap in section 7); work-map checks 13 and 14 (they do not test the light profile's `shared-scope` exclusion); `E-ITER-CYCLE` (raised at wave 3 only; a lane cycle at wave 7 fails `build map` with the message `<person>: a cycle among <keys>` and no code); `E-ITER-ROUTE-MISSING` (raised nowhere in this build); `E-ITER-USAGE` (a usage error was a stop with no code; the driver raises this code, exit 2, which makes 38 codes); `status --final` (it releases the run lock and every verb that works on the plan needs the lock, so a closed run cannot be resumed or taken over, while the requirements and the refresh text say a run needing fresh facts is resumed); the review ledger's accepted-at-cap line (`record_acceptance` has no caller, so nothing writes it to `record.md`); the light-profile ceiling (no end check tests it); and the verb line (a built verb that has a run prints `dir=<absolute path>`, which the design did not list). Whether the requirements or the code is what the approver intended is for the design's owner to confirm.
 
 Where REQ and the design disagree, the design wins. A builder must read this table before REQ.
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 55da21145..367eb9b7e 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -265,6 +265,19 @@ def test_the_skill_table_says_a_rebuild_must_change_the_map_file_to_answer_a_dri
             assert phrase in rows[code], f"{code}: {phrase}"
 
 
+def test_the_design_page_does_not_tell_what_the_code_no_longer_does() -> None:
+    # DV15 lists where the code differs from the requirements; two of its items described behaviour that later fixes removed
+    page = (REPO_ROOT / "docs" / "designs" / "sc-iteration-plan.md").read_text(
+        encoding="utf-8"
+    )
+    assert "its candidate check never runs" not in page  # `ruling add` runs it
+    assert "from `ongoing.tsv` only" not in page  # a rebuild reads the live projection
+    assert (
+        "a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories "
+        "the last live read covers, and the one of `ongoing.tsv` for the rest" in page
+    )
+
+
 # -- text rules and names ---------------------------------------------------------
 
 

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
