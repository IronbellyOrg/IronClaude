b866f7a3b7a6dbeb59104caf16f3393861c27369
Review one task for spec compliance.

Task brief: ## Task 2: Decide "this task is ours" the same way at derive and at apply

In `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, `_derive` adopts any live task with the same name and parent, while `_create_all` also compares the description and refuses other text (C-0819). Texts do not exist yet at derive, so use one shared test, in `lib/items.py`, on the lines of the item template that hold no `{{...}}` marker (F3): a description that holds those lines is this skill's item, anything else is not. ClickUp may not return a description as it was sent, so this test and the full-text comparison below use one shared normalisation on both sides: in every line drop a leading bullet marker (`-`, `*` or `+` followed by spaces) and backslash escapes before punctuation, collapse whitespace, and drop blank lines. `_read` runs it on each task and stores only the result (feature, task or neither) in `live.json`, not the text; `_derive` adopts on that result, stops with `E-CLK-STEP-ORDER` (`run read first`) when a saved row lacks it (F1), and reports a same-name, same-parent task that fails it as a finding. The tasks under a same-name feature that failed it are neither old items nor hand-made offers: `_derive` adds their ids to the `existing` set it passes to `rollover.old_items` and `rollover.handmade` (R1:N2). `_create_all` keeps its full-text comparison and uses it in recovery too (a `creating` or `unknown` line): of all same-name, same-parent tasks it adopts one that passes, and stops with `E-CLK-UNCERTAIN` if none does. The `E-CLK-UNCERTAIN` stop sentence and its `SKILL.md` error row say that no matching task is in the list, and that a same-name task with other text must be renamed or removed before `--resend` (R1:N1). Correct `refs/apply.md` to say so (F2). `refs/apply.md` and the `derive` wording in `SKILL.md` stay true.

Covers: REQ-1778002

Acceptance criteria:
- T2.AC1: A test with a hand-made task of the wanted name and other description shows `derive` does not mark the item as existing, lists a finding naming it, and no subtask is created under it; the test fails on the unchanged code.
- T2.AC2: A task created by this skill, with any filled texts, is still adopted by a later run's `derive`, and the existing flow tests in `tests/skills/iteration_clickup/test_flow.py` pass.
- T2.AC3: A saved `live.json` whose rows lack that result makes `derive` stop with `E-CLK-STEP-ORDER` (F1).
- T2.AC4: A test adds an issue to a feature after its tasks were created: a later `derive` still adopts the feature task (F3).
- T2.AC5: A test changes a fixed template line of a feature task made by this skill: `derive` offers none of its subtasks for closing (R1:N2).
- T2.AC6: A test leaves a create `unknown` with only a same-name, same-parent task of other text in the list: apply adopts nothing and stops with `E-CLK-UNCERTAIN`, and the printed stop says to rename or remove it (R1:N1); it fails on the unchanged code (F2).
- T2.AC7: A test where the fake ClickUp in `tests/skills/iteration_clickup/world.py` returns every description with `*   ` bullets, backslash escapes and changed blank lines: a later `derive` still adopts this skill's items, and recovery of an `unknown` create adopts the task instead of stopping.
- T2.AC8: The callers of `items_lib.name_items`, `items_lib.render` and `make_stub` keep working: `tests/skills/iteration_clickup/test_items.py` passes.
- T2.AC9: Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1229
Global constraints: - This plan is part 1 of 3 and delivers one pull request. Part 1 is the eight findings of the ClickUp skill: C-0724, C-0819, C-0820, C-0821, C-0822, C-0851, C-0852, C-0861.
- Part 2 (planning skill, bad input refused instead of crashing): C-0725, C-0727, C-0728, C-0729, C-0730, C-0731, C-0825. Part 3 (planning skill, refresh and run files): C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863. Parts 2 and 3 stay inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every result word, stop code and exit code that the skill texts promise stays true: the code and `SKILL.md` and `refs/` change together.
- The full `make test` is not run locally; the hosted checks are the full gate.
Start sha: b866f7a3b7a6dbeb59104caf16f3393861c27369
Diff against the start snapshot: read the file .dev/evidence/TASK-WF-issueSummary-20261227-163043/T2.diff (this task's own changes; later tasks and a formatter run may have changed the same files, so cite the current files)
Codegraph context: index_state: fresh, access: none, use Grep and Read only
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
