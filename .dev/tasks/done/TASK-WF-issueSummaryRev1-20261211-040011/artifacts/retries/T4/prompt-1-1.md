f2e4aad536e65c8e6820b17901dbb2ae6442f0ac
Review one task for spec compliance.

Task brief: ## Task 4: Remove the entry field from the result reference and the result template

Depends on: Task 3

Covers: REQ-1088002, REQ-1088004

In `src/superclaude/skills/sc-closeout-protocol/refs/result.md`: delete the `closeout.entry` row of the field table (near line 20); in the `stopped` paragraph change "the three items print `null`" to say the two items; in "The check" paragraph change the three item lines (`ISSUE`, `ENTRY`, `TASK`) to the two item lines (`ISSUE`, `TASK`); delete the `--issue-open` sentence of the "Two rules apply to every item step" paragraph, keeping the `--match differs` rule (say "One rule" if only one is left); delete the `settle.sh entry --key <key> [--issue-open] ...` row of the direct-call list and change the `check` row to "reads the two lines on standard input". Leave lines 27 and 29 as they are: they use "escalations entry" for the escalations list, and line 27 keeps the phrase "never changes the `ISSUE` line" that the tests pin. In `src/superclaude/skills/sc-closeout-protocol/templates/result.md` delete the `entry:` block (the `entry:`, `key`, `status` and `detail` lines near lines 22-25). Copy both files to their `plugins/superclaude/skills/sc-closeout-protocol/` twins.

Acceptance criteria:
- The fenced yaml block of `templates/result.md` still parses and its `closeout` mapping holds `pr`, `status`, `verdict`, `merged_by`, `merge_commit`, `match`, `pr_links_issue`, `audit`, `issue`, `task`, `escalations` and `stop`, with no `entry` key.
- A search of `templates/result.md` for `entry` finds nothing. A search of `refs/result.md` for `entry` finds only the two "escalations entry" uses (lines near 27 and 29), and a search of both files for `ENTRY`, `issue-open` and `three item` finds nothing.
- `status: complete` is still defined as "no item is `escalated`", so a run whose issue and task lines are not escalated reports `complete` with no entry line anywhere.
- `cmp` of both `src` and `plugins` pairs prints nothing.

AC ids (source order):
T4.AC1: The fenced yaml block of `templates/result.md` still parses and its `closeout` mapping holds `pr`, `status`, `verdict`, `merged_by`, `merge_commit`, `match`, `pr_links_issue`, `audit`, `issue`, `task`, `escalations` and `stop`, with no `entry` key.
T4.AC2: A search of `templates/result.md` for `entry` finds nothing. A search of `refs/result.md` for `entry` finds only the two "escalations entry" uses (lines near 27 and 29), and a search of both files for `ENTRY`, `issue-open` and `three item` finds nothing.
T4.AC3: `status: complete` is still defined as "no item is `escalated`", so a run whose issue and task lines are not escalated reports `complete` with no entry line anywhere.
T4.AC4: `cmp` of both `src` and `plugins` pairs prints nothing.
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
Start sha: f2e4aad536e65c8e6820b17901dbb2ae6442f0ac
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md b/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md
index 16802a8b0..27b94bfc7 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md
@@ -17,7 +17,6 @@ Print one YAML block last, also after a stop. It is the only output; there is no
 | `closeout.pr_links_issue` | the `links=` value of the `ISSUE` line: `closing`, `refs` or `none`; `null` when there is no `ISSUE` line |
 | `closeout.audit` | the post-merge audit of step (d): `not_run`, or the `AUDIT` line in its short form `clear how=<token>`, `flagged remaining=<k>` or `escalated why=<token>` (below) |
 | `closeout.issue` | `number`, `status`, `detail`, `note`, `handback`, `remaining_file`, `remaining`, `handback_text` (below) |
-| `closeout.entry` | `key`, `status`, `detail` |
 | `closeout.task` | `id`, `status`, `detail`, `dispatch` |
 | `closeout.escalations` | one string per escalated item: `"<item>: <the fixed sentence>"` |
 | `closeout.stop` | the STOP code, or `null` |
@@ -32,13 +31,13 @@ An `escalations` entry is the fixed sentence from `refs/settle.md` for its `why`
 
 - `complete`: no item is `escalated`.
 - `partial`: at least one item is `escalated`, and each has its sentence in `escalations`.
-- `stopped`: the verdict is not `MERGED`, or a STOP code fired. No item was written, the `status`, `detail` and other fields of the three items print `null` (the `remaining` list prints `[]`), and `stop` says why. The block is printed from wave 0 on: a STOP in wave 0 or wave 1 prints it. A STOP in wave 0 happens before any verdict exists, so `verdict` is `UNKNOWN` there. A usage stop of the command prints only the usage, before this skill starts, and no block.
+- `stopped`: the verdict is not `MERGED`, or a STOP code fired. No item was written, the `status`, `detail` and other fields of the two items print `null` (the `remaining` list prints `[]`), and `stop` says why. The block is printed from wave 0 on: a STOP in wave 0 or wave 1 prints it. A STOP in wave 0 happens before any verdict exists, so `verdict` is `UNKNOWN` there. A usage stop of the command prints only the usage, before this skill starts, and no block.
 
 ## The check
 
-Before printing, run `settle.sh check` with the three item lines (`ISSUE`, `ENTRY`, `TASK`) on standard input. It prints `CHECK ok` when each item has a status word and every `escalated` line has a `why` token that has a sentence in `refs/settle.md`. Otherwise it prints `CHECK_FAIL <item>` and exits 2: set that item to `escalated` with `why=not_reached`, put its sentence in `escalations`, set `status` to `partial`, and write `note: none` for the issue item (a `not_reached` item has no note; the same holds for an item you set to `not_reached` yourself in wave 2). An item is never silent.
+Before printing, run `settle.sh check` with the two item lines (`ISSUE`, `TASK`) on standard input. It prints `CHECK ok` when each item has a status word and every `escalated` line has a `why` token that has a sentence in `refs/settle.md`. Otherwise it prints `CHECK_FAIL <item>` and exits 2: set that item to `escalated` with `why=not_reached`, put its sentence in `escalations`, set `status` to `partial`, and write `note: none` for the issue item (a `not_reached` item has no note; the same holds for an item you set to `not_reached` yourself in wave 2). An item is never silent.
 
-Two rules apply to every item step. `--match differs` is checked first, before any read or write, so it also wins over a `done` verdict and over `--issue-open`. `--issue-open` means the issue item did not end closed, and then the entry item is `already_final` with `how=issue_open` and the report command is not run.
+One rule applies to every item step: `--match differs` is checked first, before any read or write, so it also wins over a `done` verdict.
 
 ## The hand-back (when the issue item is `settled` with `how=left_open`, or the audit is `flagged`)
 
@@ -63,9 +62,8 @@ The orchestrator may call the skill (`Skill sc:closeout-protocol`), which is the
 <S>settle.sh evidence <PR> --issue N                                            one line with dir=D; writes the evidence file (read only)
 <S>settle.sh audit <PR> --issue N --verdict F --dir D [--match M]               one line, an AUDIT line; writes nothing
 <S>settle.sh issue <PR> --issue N --verdict F --dir D [--what TEXT] [--match M] one line
-<S>settle.sh entry --key <key> [--issue-open] --pr <PR> [--match M]              one line
 <S>settle.sh task <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]  one line
-<S>settle.sh check                                                              reads the three lines on standard input
+<S>settle.sh check                                                              reads the two lines on standard input
 ```
 
 Between `evidence` and the second `issue` call the caller must itself do what the skill does: read the evidence file following `refs/done-check.md`, write the verdict file from `templates/done-verdict.md` in the directory `D` that `evidence` named, and pass `--verdict` and `--dir`. Without a verdict file the issue item is `escalated why=no_verdict` and nothing is written; a verdict is never invented. `--match` carries the `match=` value of the `MERGED` line. `task` takes the pull request number (its result text is `merged <owner>/<repo>#<PR>`) and finds the worker's task by `--dispatch` (completed whatever the verdict), else by `--title`, else by the title `<owner>/<repo>#<N>` built from `--issue`; with none of the three it prints `SETTLE_FAIL usage`. A title lookup runs only with `--issue-done`, which the caller passes when the `ISSUE` line is `settled how=closed_now` or `already_final how=already_closed` with `note=posted` or `note=already_there`; otherwise it prints `TASK escalated why=not_reached` and chooses no task. The title must match exactly one task that is not yet final: none is `none_found`, several are `escalated why=task_lookup_failed`.
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md b/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md
index 8beb16250..3317722a5 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md
@@ -19,10 +19,6 @@ closeout:
     remaining_file: <path of the verdict file or null>
     remaining: [<one line per unmet criterion>]
     handback_text: <the hand-back sentence of refs/settle.md or null>
-  entry:
-    key: <key or null>
-    status: <settled | already_final | none_found | escalated | null>
-    detail: <how or why token or null>
   task:
     id: <id or null>
     status: <settled | already_final | none_found | escalated | null>
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/result.md b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
index 16802a8b0..27b94bfc7 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
@@ -17,7 +17,6 @@ Print one YAML block last, also after a stop. It is the only output; there is no
 | `closeout.pr_links_issue` | the `links=` value of the `ISSUE` line: `closing`, `refs` or `none`; `null` when there is no `ISSUE` line |
 | `closeout.audit` | the post-merge audit of step (d): `not_run`, or the `AUDIT` line in its short form `clear how=<token>`, `flagged remaining=<k>` or `escalated why=<token>` (below) |
 | `closeout.issue` | `number`, `status`, `detail`, `note`, `handback`, `remaining_file`, `remaining`, `handback_text` (below) |
-| `closeout.entry` | `key`, `status`, `detail` |
 | `closeout.task` | `id`, `status`, `detail`, `dispatch` |
 | `closeout.escalations` | one string per escalated item: `"<item>: <the fixed sentence>"` |
 | `closeout.stop` | the STOP code, or `null` |
@@ -32,13 +31,13 @@ An `escalations` entry is the fixed sentence from `refs/settle.md` for its `why`
 
 - `complete`: no item is `escalated`.
 - `partial`: at least one item is `escalated`, and each has its sentence in `escalations`.
-- `stopped`: the verdict is not `MERGED`, or a STOP code fired. No item was written, the `status`, `detail` and other fields of the three items print `null` (the `remaining` list prints `[]`), and `stop` says why. The block is printed from wave 0 on: a STOP in wave 0 or wave 1 prints it. A STOP in wave 0 happens before any verdict exists, so `verdict` is `UNKNOWN` there. A usage stop of the command prints only the usage, before this skill starts, and no block.
+- `stopped`: the verdict is not `MERGED`, or a STOP code fired. No item was written, the `status`, `detail` and other fields of the two items print `null` (the `remaining` list prints `[]`), and `stop` says why. The block is printed from wave 0 on: a STOP in wave 0 or wave 1 prints it. A STOP in wave 0 happens before any verdict exists, so `verdict` is `UNKNOWN` there. A usage stop of the command prints only the usage, before this skill starts, and no block.
 
 ## The check
 
-Before printing, run `settle.sh check` with the three item lines (`ISSUE`, `ENTRY`, `TASK`) on standard input. It prints `CHECK ok` when each item has a status word and every `escalated` line has a `why` token that has a sentence in `refs/settle.md`. Otherwise it prints `CHECK_FAIL <item>` and exits 2: set that item to `escalated` with `why=not_reached`, put its sentence in `escalations`, set `status` to `partial`, and write `note: none` for the issue item (a `not_reached` item has no note; the same holds for an item you set to `not_reached` yourself in wave 2). An item is never silent.
+Before printing, run `settle.sh check` with the two item lines (`ISSUE`, `TASK`) on standard input. It prints `CHECK ok` when each item has a status word and every `escalated` line has a `why` token that has a sentence in `refs/settle.md`. Otherwise it prints `CHECK_FAIL <item>` and exits 2: set that item to `escalated` with `why=not_reached`, put its sentence in `escalations`, set `status` to `partial`, and write `note: none` for the issue item (a `not_reached` item has no note; the same holds for an item you set to `not_reached` yourself in wave 2). An item is never silent.
 
-Two rules apply to every item step. `--match differs` is checked first, before any read or write, so it also wins over a `done` verdict and over `--issue-open`. `--issue-open` means the issue item did not end closed, and then the entry item is `already_final` with `how=issue_open` and the report command is not run.
+One rule applies to every item step: `--match differs` is checked first, before any read or write, so it also wins over a `done` verdict.
 
 ## The hand-back (when the issue item is `settled` with `how=left_open`, or the audit is `flagged`)
 
@@ -63,9 +62,8 @@ The orchestrator may call the skill (`Skill sc:closeout-protocol`), which is the
 <S>settle.sh evidence <PR> --issue N                                            one line with dir=D; writes the evidence file (read only)
 <S>settle.sh audit <PR> --issue N --verdict F --dir D [--match M]               one line, an AUDIT line; writes nothing
 <S>settle.sh issue <PR> --issue N --verdict F --dir D [--what TEXT] [--match M] one line
-<S>settle.sh entry --key <key> [--issue-open] --pr <PR> [--match M]              one line
 <S>settle.sh task <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]  one line
-<S>settle.sh check                                                              reads the three lines on standard input
+<S>settle.sh check                                                              reads the two lines on standard input
 ```
 
 Between `evidence` and the second `issue` call the caller must itself do what the skill does: read the evidence file following `refs/done-check.md`, write the verdict file from `templates/done-verdict.md` in the directory `D` that `evidence` named, and pass `--verdict` and `--dir`. Without a verdict file the issue item is `escalated why=no_verdict` and nothing is written; a verdict is never invented. `--match` carries the `match=` value of the `MERGED` line. `task` takes the pull request number (its result text is `merged <owner>/<repo>#<PR>`) and finds the worker's task by `--dispatch` (completed whatever the verdict), else by `--title`, else by the title `<owner>/<repo>#<N>` built from `--issue`; with none of the three it prints `SETTLE_FAIL usage`. A title lookup runs only with `--issue-done`, which the caller passes when the `ISSUE` line is `settled how=closed_now` or `already_final how=already_closed` with `note=posted` or `note=already_there`; otherwise it prints `TASK escalated why=not_reached` and chooses no task. The title must match exactly one task that is not yet final: none is `none_found`, several are `escalated why=task_lookup_failed`.
diff --git a/src/superclaude/skills/sc-closeout-protocol/templates/result.md b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
index 8beb16250..3317722a5 100644
--- a/src/superclaude/skills/sc-closeout-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
@@ -19,10 +19,6 @@ closeout:
     remaining_file: <path of the verdict file or null>
     remaining: [<one line per unmet criterion>]
     handback_text: <the hand-back sentence of refs/settle.md or null>
-  entry:
-    key: <key or null>
-    status: <settled | already_final | none_found | escalated | null>
-    detail: <how or why token or null>
   task:
     id: <id or null>
     status: <settled | already_final | none_found | escalated | null>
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
