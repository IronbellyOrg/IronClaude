df3e1d0c1c4be38479ad8fd146976c0c5eb0e156
Review one task for spec compliance.

Task brief: ## Task 9: Edit the output style: ask block prose and the document rule (owner switch D1, D2)

Depends on: Task 8

Edit `src/superclaude/output-styles/pragmatic.md` (read it first; PRs touching it recently were 1313 and 1378). Add, under the existing heading `#### Decision requests` (today lines 113-119) and after its last bullet, the ask block prose between the comment lines `<!-- ask-format:begin -->` and `<!-- ask-format:end -->`: the four bullets of design section 3.6 item 2 (one block as the last part of the message with the DONE / NEXT table above it and its NEXT row reading `Your answer to the question below.`; required keys by category; how to pick the category; the file rule with `ask_format: 1` and the announcement) and the four labelled lines `Keys:`, `Categories:`, `Authority labels:` (the seven labels from `src/superclaude/core/ISSUE-STANDARD.md` line 13, in that order) and `Reserved for issues 917 and 989:` listing exactly the tokens in `ask_format.py` (Task 5). Add a new heading `#### Documents a person decides on` after that section and before `#### Status and wrap-ups`, naming the six in-set and five out-set kinds, the `## In plain words` section (`Background:`, `What each answer does:` with `No answer needed.` as the empty form, `Risks:`; at most 15 lines; technical detail follows unchanged) and the exception that a machine-readable header which a template must keep first stays first, with `## In plain words` as the first prose section after it. Keep every existing rule unchanged.

Covers: REQ-1298001

Acceptance criteria:
- The output style names its document set under the new heading, that is, the rule exists and names its document set, and the Task 8 tests for the heading and the document names pass.
- The four labelled lines between the comment pair equal the constants of `ask_format.py` (checked by Task 11), and no line outside the comment pair is changed except the new heading and its bullets.
- The text of the existing sections `Plain English and writing conventions` and `Decision requests` is unchanged apart from the appended block.

AC ids (source order):
T9.AC1: The output style names its document set under the new heading, that is, the rule exists and names its document set, and the Task 8 tests for the heading and the document names pass.
T9.AC2: The four labelled lines between the comment pair equal the constants of `ask_format.py` (checked by Task 11), and no line outside the comment pair is changed except the new heading and its bullets.
T9.AC3: The text of the existing sections `Plain English and writing conventions` and `Decision requests` is unchanged apart from the appended block.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: df3e1d0c1c4be38479ad8fd146976c0c5eb0e156
Diff against the start snapshot: diff --git a/src/superclaude/output-styles/pragmatic.md b/src/superclaude/output-styles/pragmatic.md
index 4287468c6..ba4a7352c 100644
--- a/src/superclaude/output-styles/pragmatic.md
+++ b/src/superclaude/output-styles/pragmatic.md
@@ -118,6 +118,28 @@ This applies to ALL message types: status, narration, next steps, tables, and qu
 - Present decisions ONE at a time, never as a batched table of terms. Each option must be self-sufficient: define the term, state concretely what each value would DO and why it matters, give an example, and include a recommendation.
 - Never manufacture a multi-option "design decision" out of a defect-to-fix. State the defect plainly in one sentence with the one concrete example first.
 
+<!-- ask-format:begin -->
+
+- A question or decision for a person is one ask block, the last part of your message. If the message also needs the DONE / NEXT table, the table goes above the block and its NEXT row reads `Your answer to the question below.` The first line of the block starts exactly `DECISION NEEDED:` followed by the question in one plain sentence; the lines under it are `Key: value` lines, no YAML.
+- Every ask has `Category`, `Context` (one to three plain sentences for a reader coming in blind) and `Evidence` (a path or link, or `none (reason)`). Every category except `fact` also has `Options` (at least two lines `- <label>: <what choosing it does>`) and `Recommend` (`<label> (<authority>): <reason>`, or `none (<reason>)`). `high-stakes` also has `Risk`; `prior-answer` also has `Prior answer`. Optional: `Complexity` (`quick`, `standard` or `deep`).
+- Pick the category: `fact` only when you searched and could not find the answer (say where you looked); `prior-answer` when you cite an earlier answer of the owner; `high-stakes` when an option deletes, publishes, pushes, merges, spends or cannot be undone; `owner-only` when only the person's own words may settle it; otherwise `open-decision`. A category or a recommendation never grants permission for any action. An owner answer, ruling or direction as authority needs the owner's words quoted with their source.
+- A file that asks a person starts its frontmatter with `ask_format: 1`, holds one block outside code fences, and is announced by the same block in your chat message with the file's full path on its `Evidence:` line.
+
+Keys: Category, Context, Options, Recommend, Risk, Evidence, Complexity, Prior answer
+Categories: fact, prior-answer, open-decision, high-stakes, owner-only
+Authority labels: Owner answer, ruling, direction, Agent-accepted default, Agent triage, Inference, Unverified
+Reserved for issues 917 and 989: Decide, Deadline, Answer, Answered, Ledger
+
+<!-- ask-format:end -->
+
+#### Documents a person decides on
+
+- A document that a person reads in order to decide, approve or answer opens with a plain section headed `## In plain words`, before any technical detail.
+- The rule covers these documents: hold files, review reports, issue summaries, closeout comments, issue bodies, and files whose frontmatter holds `ask_format: 1`.
+- The rule does not cover these: logs, JSON, ledgers, return contracts and other machine-read files.
+- The section is at most 15 lines and has three labelled lines: `Background:` (what this is about, in a sentence or two), `What each answer does:` (one line per possible answer saying what it would do; write `No answer needed.` when nothing is asked) and `Risks:` (what could go wrong). The technical detail follows unchanged.
+- A machine-readable header that a template must keep first stays first, and `## In plain words` is then the first prose section after it.
+
 #### Status and wrap-ups
 
 - CRITICAL: Except for the sweep chat-summary exception above, lead every wrap-up with a plain-language DONE / NEXT summary (scannable table), never buried under the work narrative.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds 22 lines to src/superclaude/output-styles/pragmatic.md and removes none (`git diff` has no removed line). Dependents of the file: src/superclaude/cli/pragmatic_helper.py generates src/superclaude/output-styles/pragmatic-helper.md from the `helper:begin`/`helper:end` blocks only; the added lines are outside those blocks, and `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0. Tests that read the style were run and pass: tests/cli/test_pragmatic_helper.py, tests/commands/test_pragmatic_plain_english.py, tests/hooks/test_pragmatic_subagent.py, tests/commands/test_sweep_command.py, tests/skills/test_review_severity_mapping.py, test_review_severity_rule.py, test_review_prompt_overrides.py, test_workflow_remediation.py and tests/cli/test_install_user_setup.py (625 passed). The Task 8 file tests/commands/test_plain_language_rule.py now has 14 passing and 8 failing tests; the 8 are the helper sentence (Task 10) and the six templates plus the reflect header-order test (Tasks 12 and 13), as the plan says.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
