e9e9750be45d502cf9f9cdf2b04052efc0dcc8fe
Review one task for spec compliance.

Task brief: 
## Task 9: Complete `docs/designs/peer-coordinator-checks.md` with statuses, dispositions, the regression gate and the closing line

Depends on: Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

Covers: REQ-1091001, REQ-1091002, REQ-1091003, REQ-1091004, REQ-1091005, REQ-1091006

Complete the index following merged requirements 2.4, 5.1, 6.3 and section 7 and 7.1. Fill the `Checks` table from the five records (latest record id and date, `record present`, `check status`, `evidence basis`, `REQ disposition (met or open)`, `remaining blocker`): a disposition is `met` only for an `answered` check whose reviewer steps V1 to V6 (merged requirements 5.2) pass, and an `inconclusive` check is `open`; the executor never sets `met` on an `inconclusive` record, and six files existing makes no requirement `met`. Fill the acceptance table with each requirement, its evidence file, finding ids and verification. Set the disposition of the rule-text requirement by the hit rule of 6.2 step 6 and record the results of checks C1 to C6 of 6.3 (the diff gate before any commit uses `git status --porcelain` and `git diff --name-only HEAD`; allowed paths are `docs/designs/peer-coordinator-*.md` and `.dev/tasks/`; `.dev/issues/` and `.dev/brainstorms/` are untracked working material). Write the "How to cite a record" paragraph of 2.6. Regression gate (merged requirements section 7): first check with the Glob tool that `.claude/skills`, `.claude/agents` and `.claude/commands` exist in the worktree; if they are absent, record `make verify-sync` as `blocked: dev copies absent in this worktree`, never run `make sync-dev` without an owner answer, and end the run's report with a `DECISION NEEDED:` line asking whether `make sync-dev` may run (it writes only gitignored `.claude/` paths and its output is never staged). Run `uv run pytest` and `make lint` one command per call (and `make verify-sync` when the copies exist) and record per command the UTC start time, the git commit hash, the exact command, the exit code, the last summary line, the duration and `pass`, `fail` or `not run: <reason>`; a non-zero exit is `fail`, a timeout is not a pass, and a failure is investigated by whether a changed file is read by the failing test, fixed when it is, or recorded as `fails independently of this change` when no changed path is read. Keep the full command output under `./artifacts/regression-gate.md` in this package. Add the markdownlint row: run `uv run pre-commit run markdownlint --files <the six files>` only if `uv run pre-commit --version` exits 0, otherwise record `not run: pre-commit not available` (an allowed value). Add the closing section "Closing the issue" (7.1): `Fixes IronbellyOrg/IronClaude#1091` is allowed only when every requirement shows `met`; any `open` disposition requires `Refs IronbellyOrg/IronClaude#1091`; state which line the dispositions of this record allow.

Acceptance criteria:
- T9.AC1: `docs/designs/peer-coordinator-checks.md` maps every requirement to its named evidence file with check status, evidence basis, disposition and blocker, and every row agrees with the status string inside the matching evidence file.
- T9.AC2: The regression results table holds one row per command with exit code and summary line, a failure is never written as a pass, and the full output sits in `./artifacts/regression-gate.md`; when the dev copies are absent the `make verify-sync` row reads `blocked: dev copies absent in this worktree`.
- T9.AC3: The `Closing the issue` section names `Refs IronbellyOrg/IronClaude#1091` unless all six dispositions are `met`, and the rule-text requirement shows its hit-rule disposition with checks C1 to C6 recorded.
- T9.AC4: The diff gate shows only `docs/designs/peer-coordinator-*.md` and `.dev/tasks/` paths changed or staged, no file under `src/`, `plugins/`, `tests/` or `.claude/` changed, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` passes.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: e9e9750be45d502cf9f9cdf2b04052efc0dcc8fe
Diff against the start snapshot: 
diff --git a/tmp/ic1091-old/peer-coordinator-checks-t9.md b/docs/designs/peer-coordinator-checks.md
index 73db9491e..9694795ad 100644
--- a/tmp/ic1091-old/peer-coordinator-checks-t9.md
+++ b/docs/designs/peer-coordinator-checks.md
@@ -1,27 +1,27 @@
 # Peer coordinator checks: index, rule-text guard and regression results (PCC-IDX)
 
-Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; skeleton only, every result cell is filled by a later task (pending).
+Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63 (no commit was made by this work); read the five evidence files `docs/designs/peer-coordinator-discovery-check.md`, `docs/designs/peer-coordinator-reply-wakeup-check.md`, `docs/designs/peer-coordinator-permission-modes-check.md`, `docs/designs/peer-coordinator-hook-feasibility-check.md` and `docs/designs/peer-coordinator-real-prompt-check.md`, checked their fields, findings and status strings mechanically, ran the rule-text scan of existing rule text, and ran the regression commands. This file adds no rule text and edits no existing text.
 
 ## Checks
 
 | Check id | File | REQ | Latest record id | Latest record date | Record present | Check status | Evidence basis | REQ disposition (met or open) | Remaining blocker |
 |---|---|---|---|---|---|---|---|---|---|
-| PCC-D | `docs/designs/peer-coordinator-discovery-check.md` | REQ-1091001 | PCC-D-R1 | 2026-12-11 | pending | pending | pending | pending | pending |
-| PCC-W | `docs/designs/peer-coordinator-reply-wakeup-check.md` | REQ-1091002 | PCC-W-R1 | 2026-12-11 | pending | pending | pending | pending | pending |
-| PCC-M | `docs/designs/peer-coordinator-permission-modes-check.md` | REQ-1091003 | PCC-M-R1 | 2026-12-11 | pending | pending | pending | pending | pending |
-| PCC-H | `docs/designs/peer-coordinator-hook-feasibility-check.md` | REQ-1091004 | PCC-H-R1 | 2026-12-11 | pending | pending | pending | pending | pending |
-| PCC-R | `docs/designs/peer-coordinator-real-prompt-check.md` | REQ-1091005 | PCC-R-R1 | 2026-12-11 | pending | pending | pending | pending | pending |
+| PCC-D | `docs/designs/peer-coordinator-discovery-check.md` | REQ-1091001 | PCC-D-R1 | 2026-12-11 | yes | inconclusive | observed (F2, F3), documented (F1) | open | D2 is partial: by the script's own name tests no coordinator-named live session was seen in three samples; a later record needs a live row named `ORCH-` or `COORD-` in at least two of three samples, or the owner's acceptance of the `Coordinator` worktree with live terminals as the definition of a live coordinator; reliability across scheduled runs is not shown |
+| PCC-W | `docs/designs/peer-coordinator-reply-wakeup-check.md` | REQ-1091002 | PCC-W-R1 | 2026-12-11 | yes | inconclusive | documented (F1, F3, F4), unverified (F2) | open | F2: no source says that a coordinator blocked in a wait is woken inside it, the two sources differ on when a message is seen, and no observation exists (queueing is not wake-up); the deferred probe is the way to answer it |
+| PCC-M | `docs/designs/peer-coordinator-permission-modes-check.md` | REQ-1091003 | PCC-M-R1 | 2026-12-11 | yes | inconclusive | documented (F2, F3), unverified (F1, F4) | open | the permission modes coordinators run in are not established, the two sources disagree on messages between two different modes of the same class, plan mode is not sorted by its name, and no source distinguishes a WC-18 question from another message |
+| PCC-H | `docs/designs/peer-coordinator-hook-feasibility-check.md` | REQ-1091004 | PCC-H-R1 | 2026-12-11 | yes | inconclusive | documented (F1, F5, F6), unverified (F2, F3, F4) | open | no source read lists the hook input of `SendMessage` and none was captured, the read-only judgement is a design reading and not a run, and the hours are estimates and not measured |
+| PCC-R | `docs/designs/peer-coordinator-real-prompt-check.md` | REQ-1091005 | PCC-R-R1 | 2026-12-11 | yes | answered | observed (F1 to F5); F6 (R6, optional part (c)) is `unverified` with its own status `inconclusive` and is outside the status rule | met | none (R6 is recorded beside the status and does not block it) |
 
 ## Acceptance criteria
 
 | REQ | Evidence file | Finding ids that answer it | Verification | REQ disposition (met or open) |
 |---|---|---|---|---|
-| REQ-1091001 | `docs/designs/peer-coordinator-discovery-check.md` | pending | pending | pending |
-| REQ-1091002 | `docs/designs/peer-coordinator-reply-wakeup-check.md` | pending | pending | pending |
-| REQ-1091003 | `docs/designs/peer-coordinator-permission-modes-check.md` | pending | pending | pending |
-| REQ-1091004 | `docs/designs/peer-coordinator-hook-feasibility-check.md` | pending | pending | pending |
-| REQ-1091005 | `docs/designs/peer-coordinator-real-prompt-check.md` | pending | pending | pending |
-| REQ-1091006 | `docs/designs/peer-coordinator-checks.md` (parts 4 and 5) | pending | pending | pending |
+| REQ-1091001 | `docs/designs/peer-coordinator-discovery-check.md` | PCC-D-R1-F1 to F3 (D1 to D3) | V1 to V4 and V6 read in the file, V5 by the task review (see "Verification V1 to V6"); the Method lists three samples of each listing, each scored on its own, other projects' rows appear only as counts | open (the check is `inconclusive`) |
+| REQ-1091002 | `docs/designs/peer-coordinator-reply-wakeup-check.md` | PCC-W-R1-F1 to F4 (W1 to W4) | V1 to V4 and V6 read in the file, V5 by the task review; the words "queueing is not wake-up" are in finding F2 | open (the check is `inconclusive`) |
+| REQ-1091003 | `docs/designs/peer-coordinator-permission-modes-check.md` | PCC-M-R1-F1 to F4 (M1 to M4), and the matrix | V1 to V4 and V6 read in the file, V5 by the task review; the matrix has six rows, six columns and no empty cell | open (the check is `inconclusive`) |
+| REQ-1091004 | `docs/designs/peer-coordinator-hook-feasibility-check.md` | PCC-H-R1-F1 to F6 (H1 to H6) | V1 to V4 and V6 read in the file, V5 by the task review; each enforcement point has a verdict word, a file list, low and high hours by cost line and runtime calls per message, labelled "estimate, not measured" | open (the check is `inconclusive`) |
+| REQ-1091005 | `docs/designs/peer-coordinator-real-prompt-check.md` | PCC-R-R1-F1 to F5 (R1 to R5); F6 (R6) is recorded beside, outside the status | V1 to V6 pass (see "Verification V1 to V6"); R1 to R3 come before R4 in the file; R3 is a section comparison against `origin/integration`; the result carries the label "static real-prompt check, no launch" | met |
+| REQ-1091006 | `docs/designs/peer-coordinator-checks.md` (parts 4 and 5) | the term-to-check table and the scan table above | C1 to C6, recorded below | open (two pre-existing hits state a behaviour before its check, see the scan result) |
 
 ## Rule-text guard
 
@@ -40,7 +40,7 @@ Finding ids are written without the record number; the latest record of each fil
 
 ### Baseline scan of existing text
 
-Scope, tool and unit. Surfaces: the three repository copies `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md` and the mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and the two installed copies (`WORKER-CONTRACT.md` and `HOW-WE-WORK.md` in the user's Claude folder, host path). On those surfaces nine terms were searched case-insensitively as plain substrings, with no "peer on the same line" filter: `wake`, `reasonable wait`, `ListAgents`, `orca terminal list`, `orca worktree list`, `permission mode`, `expire`, `seconds`, `minutes`. On `src/superclaude/commands`, `src/superclaude/skills`, `src/superclaude/agents` and the rest of `plugins/superclaude` the four narrower terms `peer`, `ListAgents`, `wake` and `WC-18` were searched the same way. A hit is one match of one term; a row of the scan table is one matching line (or, for the narrow scan, the matching lines of one file that are the same kind), and the match counts of the rows add up to the search counts below. Date of the run: 2026-12-11 UTC. Tools: `grep -o -i -F` with a term file for the three repository copies, the Grep tool for the installed copies (a Bash text naming the installed path is blocked by the launch-level guard), `git grep -i -F -c` for the narrow terms, and `git show origin/integration:<path>` for the integration side (the local ref, commit b4417681b, no fetch). Nothing was edited.
+Scope, tool and unit. Surfaces: the three repository copies `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md` and the mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and the two installed copies (`WORKER-CONTRACT.md` and `HOW-WE-WORK.md` in the user's Claude folder, host path). On those surfaces nine terms were searched case-insensitively as plain substrings, with no "peer on the same line" filter: `wake`, `reasonable wait`, `ListAgents`, `orca terminal list`, `orca worktree list`, `permission mode`, `expire`, `seconds`, `minutes`. On `src/superclaude/commands`, `src/superclaude/skills`, `src/superclaude/agents` and the rest of `plugins/superclaude` the four narrower terms `peer`, `ListAgents`, `wake` and `WC-18` were searched the same way. A hit is one match of one term; a row of the scan table is one matching line (or, for the narrow scan, the matching lines of one file that are the same kind), and the match counts of the rows add up to the search counts below. Date of the run: 2026-12-11 UTC. Tools: `grep -o -i -F` with a term file for the three repository copies and, per match, for the narrow terms, the Grep tool for the installed copies (a Bash text naming the installed path is blocked by the launch-level guard), `git grep -i -F -c` for the narrow terms on the integration side and for the matching-line counts, and `git show origin/integration:<path>` for the integration copies (the local ref, commit b4417681b, no fetch). Nothing was edited.
 
 Search counts per surface (matches in lines; per-term matches):
 
@@ -196,14 +196,38 @@ Follow-up for a separate issue, not done here: reword the discovery clause of WC
 
 Hours spent on this scan: about 0.1 hours by the host clock (14:02 to 14:08 UTC on 2026-12-11), including the search, the reading of the long lines and the writing of this section; the allocation is 0.75 hours, and the scan was not cut.
 
+### Verification V1 to V6 and checks C1 to C6
+
+Reviewer steps V1 to V6 for the five evidence files (merged requirements 5.2). V1 (file begins with an H1, has the five field rows and every template heading), V3 (every finding row has a class and source ids that exist in that record's Sources table) and V4 (an `answered` file has no `unverified` or `partial` finding among R1 to R5; an `inconclusive` file's Status names each `unverified` finding) were run mechanically on 2026-12-11 over all five files and passed: findings counted 3, 4, 4, 6 and 6, no bad row, and the Status string of each `inconclusive` file names its `unverified` findings. V2 is this file's Checks table, whose status strings equal the `Status` field of each file (inconclusive, inconclusive, inconclusive, inconclusive, answered). V5 (re-reading the cited lines of `observed` findings) and V6 (the Method lists every command) were done by the task review of each file, not by a separate mechanical run. PCC-R-R1-F6 is `unverified` and is outside the status rule by design, so V4 does not apply to it.
+
+| Check | Result | Evidence |
+|---|---|---|
+| C1 diff gate, before any commit | pass | `git status --porcelain` lists only untracked paths: the five evidence files, this index, `.dev/tasks/` packages, and the untracked working material `.dev/issues/1091/`, `.dev/brainstorms/20261211-peer-coordinator-checks/` and `.dev/reflect/pre-designSpec-20261211122037/`; `git diff --name-only HEAD` and `git diff --name-only --cached` print nothing; no path under `src/`, `tests/`, `plugins/` or the project Claude folder appears. The form after a commit was not run, because no commit is made by this work. |
+| C2 gate table present | pass | the table above names four check files, all present |
+| C3 scan table present and counted | pass | every surface of the scan has rows, the rows add up to the per-surface search counts, the six known hits are rows W31, W32, H3, H4 and the two mirror rows, and each disclaimer is counted once per file (five files) |
+| C4 word guard | pass | five hits of a duration next to the words wait, expire or wake, all in this file, all quoted hit text of the scan table (rows W01, W02, W05, W29 and H2), none a statement of this record |
+| C5 normative-word guard | pass | `MUST` appears on six lines of the new files outside fenced quotes: lines 77, 86, 124, 125 and 154 of this file quote the scanned rule text of `WORKER-CONTRACT.md:391` and `HOW-WE-WORK.md:387` and the pin phrases of the tests; the sixth, in the wake-up record, sits inside a fenced quote of line 395 of the contract. Each has the verdict `procedural, not a behaviour claim` (quoted text); none states a behaviour of its own. `SHALL` and `SHOULD` do not appear. |
+| C6 disposition | open | the hit rule of the scan: two pre-existing hits (`WORKER-CONTRACT.md:391`, `HOW-WE-WORK.md:387` and its mirror) have the verdict `states a behaviour before its check`, so REQ-1091006 is `open`; none is of class `new` |
+
 ## How to cite a record
 
-pending
+A later rule change (another issue, not this one) that states a fixed wait, a wake-up guarantee, a discovery command or permission-mode behaviour must quote, in its issue or pull request text and in the test that pins it, the finding id (for example `PCC-W-R1-F2`), the record date and the evidence class. The rule may state the behaviour only when the finding's class is `observed`, or `documented` from a source the owner accepted in that same issue. A finding in class `unverified`, or any finding in a record whose status is `inconclusive`, is not a basis for rule text. This paragraph is the whole interface between the evidence set and later rule work. A rule that is copied to the installed folder cannot link a path inside this repository, so it cites the record id and finding id; the path is meaningful only in a checkout.
 
 ## Regression results
 
-pending
+Run from the worktree root, one command per call, at commit 8ba750f63 with the new files untracked. The full output is in `.dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md` (the path of this plan package; it moves with the package when the package is archived).
+
+| Order | Start (UTC) | Commit | Command | Exit code | Last summary line | Duration | Result |
+|---|---|---|---|---|---|---|---|
+| 1 | 2026-12-11 14:19:20 | 8ba750f63 | `uv run pytest` | 1 | `17 failed, 34720 passed, 71 skipped, 2 xfailed, 9 warnings, 11 errors in 1993.90s (0:33:13)` | 1999 s | fail |
+| 2 | 2026-12-11 14:53:10 | 8ba750f63 | `make lint` | 0 | `All checks passed!` | 2 s | pass |
+| 3 | not started | 8ba750f63 | `make verify-sync` | not run | none | none | blocked: dev copies absent in this worktree |
+| 4 | not started | 8ba750f63 | `uv run pre-commit run markdownlint --files <the six files>` | not run | none | none | not run: pre-commit not available (`uv run pre-commit --version` exited 2) |
+
+The pytest run is a `fail`, not a pass. Investigation: 17 tests failed and 11 errored, in three groups. (1) 23 results in eight files under `tests/audit/` (12 failed, 11 errored) and none of them reads a path of this work: they compare `src/superclaude/agents` with the copies in the project Claude folder, which is missing in this worktree (the output shows `MISSING in .claude/agents/` for every agent); a search of `tests/audit/` for `peer-coordinator` and `docs/designs` finds nothing. (2) `tests/cli/test_verify_sync_hooks.py` (V1, V2, V7): the same missing dev copies. (3) `tests/cli/eval/test_claude_process_adapter.py` (two tests): the test runs `python -m ruff` in the project virtual environment, which has no `ruff` module (`No module named ruff`); `make lint`, which runs ruff through `uv run`, passes. The only test that reads the new files, `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py`, passed in every per-task run and is not among the failures of this run. The failures therefore read: `fails independently of this change: no changed path is read by the failing tests`. The gate is not passed. Whether the base commit is green was not checked; the failures name the absent dev copies and the missing module, so they would be expected on the base commit in this worktree too (not verified).
+
+Dev copies: the Glob tool found no skills, agents or commands copies in the project Claude folder of this worktree, so `make verify-sync` is blocked and `make sync-dev` was not run, because it needs an owner answer (it writes only ignored paths of that folder and its output is never staged). The decision is asked at the end of the run's report.
 
 ## Closing the issue
 
-pending
+A pull request may name issue 1091 with `Fixes IronbellyOrg/IronClaude#1091` only when this index shows `met` for all six requirements. Five of the six show `open` (REQ-1091001 to REQ-1091004 and REQ-1091006) and only REQ-1091005 shows `met`, so the line these dispositions allow is `Refs IronbellyOrg/IronClaude#1091`. No pull request, commit or push was made by this work. An unattended run cannot receive an owner ruling in time; the open dispositions stay open until a later dated record or amendment, and a dated amendment line may be added to a disposition cell of this index without deleting an earlier line.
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
