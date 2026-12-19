7d4f3cff1cb8844508240ec7f4c59efdb0d9a67b
Review one task for spec compliance.

Task brief: Task T3. Its text and acceptance criteria (AC ids in source order):

## Task 3: Make `refs/files.md` the run and state table only and settle which steps read `refs/rollover.md`

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md` (50 lines) and, only if it disagrees, line 3 of `src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md`. Follow revised-design.md sections 2 (item 1), 3.9 and 4.1.

- `refs/files.md`: delete the section "The skill folder" (the table of lines 7 to 24 and the sentence "Class B is eleven templates ..." at line 26), since that table now lives in `SKILL.md`; change the intro (line 3, "Two tables ...") to say this is one table, the run and state files a run writes; keep the "Run and state files" table word for word.
- `refs/rollover.md` line 3 already reads "Read at S2 when `derive` has run, and again at S4". Keep it consistent with the Steps table row and the Files row of Task 1 (S2 and S4); change it only if it says otherwise. `refs/handmade.md` stays S2 only.

Acceptance criteria:
- `refs/files.md` holds one table, the run and state files table, unchanged in its rows, and no row about the skill folder.
- `refs/rollover.md` line 3, the S4 row of the Steps table in `SKILL.md` and the `rollover.md` row of the Files table all say S2 and S4 (read at S2 when `derive` has run, again at S4).

AC ids:
T3.AC1: `refs/files.md` holds one table, the run and state files table, unchanged in its rows, and no row about the skill folder.
T3.AC2: `refs/rollover.md` line 3, the S4 row of the Steps table in `SKILL.md` and the `rollover.md` row of the Files table all say S2 and S4 (read at S2 when `derive` has run, again at S4).
Global constraints: 
## Constraints

- Inputs are snapshots in this package: ./artifacts/inputs/audit-result.md (section 4 is the change list), ./artifacts/inputs/revised-design.md (the governing wording; sections 3, 4 and 5), ./artifacts/inputs/merged-requirements.md (sections 4.2 to 4.4 hold the eleven matrix rows and the check list) and ./artifacts/inputs/evidence.md. Where revised-design.md and merged-requirements.md differ, revised-design.md wins (its section 2 lists the differences). Verify each line number against the live files before acting; line numbers were read on 15 December 2026 at the head of this branch.
- No replacement number: a count may appear only as a measured fact, never as a limit or a rule. Closed lists (the 32 codes, the 14 templates) are compared by name. The runtime guards of the scripts (the team file 64 KB bound, the page limit `max_pages` with `E-CLK-PAGE-CAP`) stay.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit the finished C-1 package under `.dev/tasks/done/`, `tests/skills/test_iteration_plan_protocol.py`, any script under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, any template, or the four data files other than the five `told` sentences of `data/error-codes.json`. The ClickUp tests import nine names from the planning test module (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` in the protocol test; `DENY_BRANCHES`, `DENY_NAMES` in the command test); `_section(text, start, end)` raises `ValueError` when a heading is missing because it uses `text.index`.
- The skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), nor a turn-end marker phrase such as "approve the plan" (`tests/skills/test_turn_end_marker.py` lines 30 to 41, which scans `.md` files only) without a `DECISION NEEDED:` line near it. No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call or a GitHub write. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff version pinned by the project. Never print the token.
- Review cap: three review attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md`; the executor's later attempts (A4 and A5 of its retry ladder) are not used.
- The per-kind and per-count asserts of `tests/skills/iteration_clickup/test_data_files.py` (`KIND_COUNTS` and the `len(codes)` check) are not edited: the request names only the two static tests. The result file records this as a known gap.
- The skill text and the command are also scanned for git and GitHub write verbs by `tests/skills/test_worker_contract.py` (`git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `remove`, as well as `gh api` and `gh pr`); the new text avoids all of them.
- The second copy of the design in the planning-skill worktree is another worktree's file and is not touched.
- C-1's plan criterion that a ref may not be over-long is superseded by this increment: no test limits the length of a skill text file.
Start sha: 7d4f3cff1cb8844508240ec7f4c59efdb0d9a67b
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
index a715cc8d7..ead90f02c 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
@@ -1,29 +1,6 @@
 # Files
 
-Two tables. The first names every file of this skill folder once. The second is the run and state files a run writes, in short form.
-
-## The skill folder
-
-| Files | What they are |
-|---|---|
-| `SKILL.md` | The router: steps S0 to S9 and the rules. |
-| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | Data: the ClickUp calls with their evidence, the 32 codes, the refused words, the closed word lists. |
-| `refs/intake.md`, `refs/import.md`, `refs/read.md`, `refs/derive.md`, `refs/texts.md`, `refs/preview.md` | Steps S0 to S4 (intake and import are S0). |
-| `refs/rollover.md`, `refs/handmade.md` | The rollover review and hand-made task report text. |
-| `refs/approve.md`, `refs/apply.md` | S5 and S6 to S8, not built in this version. |
-| `refs/return-contract.md`, `refs/errors.md`, `refs/files.md` | S9 and the result block; the 32 codes as a table; this file. |
-| `scripts/iterclick.py` | The one driver, one verb per mechanical step. |
-| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | Package marker; team file loader; run folder, locks and contract file; planning run reader; journal and mapping. |
-| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | The one ClickUp client; the read-only GitHub reader; the rollover rules; item text and its checks; the preview rows and owner file text; the approval digest. |
-| `templates/record.md`, `templates/texts.md` | Class A (2): stubs filled in place. |
-| `templates/prompts/prompt-clickup-text.md` | Class P (1): the worker prompt. |
-| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | Class B: a feature item and a task item. |
-| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | Class B: the three owner files. |
-| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | Class B: the close comments. |
-| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | Class B: the receipt, the result block, the status report. |
-| `templates/build/probe-results.md` | Class B: scaffold for the C-0 write half, not built in this version. |
-
-Class B is eleven templates: ten above and the probe one. Fourteen templates in all.
+One table: the run and state files a run writes, in short form. The files of the skill folder itself are in the table `## Files of this skill` of `SKILL.md`.
 
 ## Run and state files
 

Q2b note: no code symbol changed; the protocol test (tests/skills/test_iteration_clickup_protocol.py check_file_table and check_template_rows) still reads the removed table and is retargeted in a later task of the plan. refs/rollover.md line 3 was left as it was because it already says S2 and again at S4.


Codegraph context:
index_state: fresh
checked_at: 2026-12-15T02:59:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): see the note after the diff, if any.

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
