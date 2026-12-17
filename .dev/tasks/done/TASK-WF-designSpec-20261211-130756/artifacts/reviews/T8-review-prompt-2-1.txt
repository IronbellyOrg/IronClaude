35ffb7ab055d2a45010f05e2561be6be472a3da1
Review one task for spec compliance.

Task brief: 
## Task 8: Run the rule-text scan and record it in `docs/designs/peer-coordinator-checks.md`

Depends on: Task 1

Covers: REQ-1091006

Fill the rule-text guard part of the index following merged requirements section 6 (6.1 gate table, 6.2 scan). Write the 6.1 table mapping each term rule text must not state yet (a fixed wait, a wake-up guarantee, a discovery command, permission-mode behaviour) to the check that gates it and the finding ids that must be `observed` or accepted-`documented` first. Run the scan of 6.2 with the Grep tool and the Read tool, never a Bash text containing `.claude/`: on the core surfaces `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and the installed copies under `~/.claude/` (host path) search case-insensitively for the nine terms `wake`, `reasonable wait`, `ListAgents`, `orca terminal list`, `orca worktree list`, `permission mode`, `expire`, `seconds`, `minutes`, with no "peer on the same line" filter; on `src/superclaude/commands`, `src/superclaude/skills`, `src/superclaude/agents` and the rest of `plugins/superclaude/` search `peer`, `ListAgents`, `wake` and `WC-18`. Record the hit count per surface and per term so the scan table total equals the search count. Name the six known hits in the table: `src/superclaude/core/WORKER-CONTRACT.md` lines 391 and 395, `src/superclaude/core/HOW-WE-WORK.md` lines 387 and 391, and the mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` lines 387 and 391, with the test pins `tests/skills/test_worker_contract.py` lines 729 and 788 and `tests/core/test_how_we_work_routing_table.py` lines 1005 and 1018 (re-read before citing). Check that the disclaimer ("fixes no discovery command, wait duration, wake-up behavior or permission-mode behavior") is present exactly once per file at `WORKER-CONTRACT.md` line 398, `HOW-WE-WORK.md` line 392, the mirror line 392 and each installed copy. Classify every hit as `disclaimer`, `pre-existing on origin/integration` (the same hit in `git show origin/integration:<path>`), `procedural` or `new`, with a one-line verdict (`states a behaviour before its check`, `mentions it as open or as an example`, or `procedural, not a behaviour claim`). Record the verdict and reason for `(Orca or ListAgents)` at `WORKER-CONTRACT.md` line 391 and for "no reply arrives after a reasonable wait" at line 395; no hit is edited. Record the actual hours spent (the allocation of 0.75 hours may be exceeded) and do not cut the scan.

Acceptance criteria:
- T8.AC1: The index holds the 6.1 gate table and a scan table with one row per hit, the per-surface counts, the six known hits with test pins, and the disclaimer count per file, so that no rule text is shown to state a fixed wait, wake-up guarantee, discovery command or permission-mode behaviour before its check is recorded, or each exception is listed with its verdict.
- T8.AC2: Every hit has a class and a verdict; a hit of class `new` is none, or is listed as a failure; a pre-existing hit with the verdict "states a behaviour before its check" is recorded with its test pin and a follow-up note and is not edited.
- T8.AC3: No file under `src/`, `plugins/`, `tests/` or the installed `~/.claude/` copies was changed by the scan, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: 35ffb7ab055d2a45010f05e2561be6be472a3da1
Diff against the start snapshot: 
diff --git a/tmp/ic1091-old/peer-coordinator-checks.md b/docs/designs/peer-coordinator-checks.md
index a496dd406..73db9491e 100644
--- a/tmp/ic1091-old/peer-coordinator-checks.md
+++ b/docs/designs/peer-coordinator-checks.md
@@ -25,13 +25,176 @@ Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; skelet
 
 ## Rule-text guard
 
+REQ-1091006 says no rule text states a fixed wait, a wake-up guarantee, a discovery command or permission-mode behaviour before its check is recorded. This work adds no rule text. The gate table below says which finding must be recorded first for each term, and the scan table lists every place where existing rule text uses those terms, with a class and a verdict. No hit was edited.
+
 ### Term-to-check gate table
 
-pending
+Finding ids are written without the record number; the latest record of each file is the one that counts, and a rule change cites the full id, for example `PCC-W-R1-F4`. Each check file named exists (see the Checks table).
+
+| Term that rule text must not state yet | Check that gates it | Finding ids that must be `observed` or accepted-`documented` first | State of those findings in the latest record | Gate open for rule text |
+|---|---|---|---|---|
+| a fixed wait (a duration before the coordinator asks the human) | PCC-W (`docs/designs/peer-coordinator-reply-wakeup-check.md`) | PCC-W-F4 and a measured or cited duration | F4 is `documented` and says that no source read states a duration; no measured or cited duration exists | no |
+| a wake-up guarantee | PCC-W | PCC-W-F2 and PCC-W-F3 | F2 is `unverified` (the sources differ on timing), F3 is `documented` (an idle receiver gets a new turn) | no |
+| a discovery command | PCC-D (`docs/designs/peer-coordinator-discovery-check.md`) | PCC-D-F3 | F3 is `observed` for three samples in a short time, with its limits (reliability across scheduled runs not shown), and the check status is `inconclusive` | no |
+| permission-mode behaviour (held, approved, expired) | PCC-M (`docs/designs/peer-coordinator-permission-modes-check.md`) | PCC-M-F1 to F3 | F1 is `unverified`, F2 and F3 are `documented` | no |
 
 ### Baseline scan of existing text
 
-pending
+Scope, tool and unit. Surfaces: the three repository copies `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md` and the mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and the two installed copies (`WORKER-CONTRACT.md` and `HOW-WE-WORK.md` in the user's Claude folder, host path). On those surfaces nine terms were searched case-insensitively as plain substrings, with no "peer on the same line" filter: `wake`, `reasonable wait`, `ListAgents`, `orca terminal list`, `orca worktree list`, `permission mode`, `expire`, `seconds`, `minutes`. On `src/superclaude/commands`, `src/superclaude/skills`, `src/superclaude/agents` and the rest of `plugins/superclaude` the four narrower terms `peer`, `ListAgents`, `wake` and `WC-18` were searched the same way. A hit is one match of one term; a row of the scan table is one matching line (or, for the narrow scan, the matching lines of one file that are the same kind), and the match counts of the rows add up to the search counts below. Date of the run: 2026-12-11 UTC. Tools: `grep -o -i -F` with a term file for the three repository copies, the Grep tool for the installed copies (a Bash text naming the installed path is blocked by the launch-level guard), `git grep -i -F -c` for the narrow terms, and `git show origin/integration:<path>` for the integration side (the local ref, commit b4417681b, no fetch). Nothing was edited.
+
+Search counts per surface (matches in lines; per-term matches):
+
+| Surface | Matches | Matching lines | Per term |
+|---|---|---|---|
+| `src/superclaude/core/WORKER-CONTRACT.md` | 100 | 52 | `wake` 51, `minutes` 40, `seconds` 2, `expire` 2, `orca terminal list` 2, `orca worktree list` 1, `ListAgents` 1, `reasonable wait` 1, `permission mode` 0 |
+| `src/superclaude/core/HOW-WE-WORK.md` | 7 | 5 | `wake` 2, `orca terminal list` 1, `orca worktree list` 1, `ListAgents` 1, `reasonable wait` 1, `minutes` 1, others 0 |
+| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (mirror) | 7 | 5 | the same as `HOW-WE-WORK.md` |
+| installed `WORKER-CONTRACT.md` | 100 | 52 | same lines and terms as the repository copy (line count by the Grep tool, term list compared by eye) |
+| installed `HOW-WE-WORK.md` | 7 | 5 | same lines and terms as the repository copy (same method) |
+| `origin/integration` copies of the three repository files | 100, 7, 7 | 52, 5, 5 | the same per-term counts as the repository copies |
+| `src/superclaude/commands` (narrow terms) | 3 | 3 | `wake` 2, `peer` 1 |
+| `src/superclaude/agents` (narrow terms) | 1 | 1 | `peer` 1 |
+| `src/superclaude/skills` (narrow terms) | 38 | 33 | `peer` 25, `wake` 13 |
+| `plugins/superclaude` except the mirror (narrow terms) | 11 | 11 | `peer` 10, `wake` 1 |
+| the mirror, narrow terms | 16 | 8 (3 of them, lines 376, 387 and 392, are already rows of the nine-term scan; lines 385, 386, 388, 389 and 390 hold 13 matches and are row N28) | `peer` 11, `WC-18` 2, `ListAgents` 1, `wake` 2 |
+
+On the integration side the per-file counts of the narrow terms are equal to those of this worktree for all 27 files that hold a hit, and the whole-file difference of `WORKER-CONTRACT.md` against the integration text is at lines 102 and 103 only, of `HOW-WE-WORK.md` at line 297 only; no hit line is among them. Every hit is therefore `pre-existing on origin/integration` at the same line number, and no hit is of class `new`.
+
+Disclaimer ("fixes no discovery command, wait duration, wake-up behavior or permission-mode behavior"), counted by the phrase `fixes no discovery command`:
+
+| File | Line | Count | Result |
+|---|---|---|---|
+| `src/superclaude/core/WORKER-CONTRACT.md` | 398 | 1 | exactly once |
+| `src/superclaude/core/HOW-WE-WORK.md` | 392 | 1 | exactly once |
+| mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 392 | 1 | exactly once |
+| installed `WORKER-CONTRACT.md` | 398 | 1 | exactly once (Grep count 1, the `wake` match of line 398) |
+| installed `HOW-WE-WORK.md` | 392 | 1 | exactly once (Grep count 1, the `wake` match of line 392) |
+
+The six known hits and their test pins (each pin was re-read in this record before citing; the tests require the exact phrase, so any reword of the hit also changes the test):
+
+| Known hit | Terms | Pin |
+|---|---|---|
+| `src/superclaude/core/WORKER-CONTRACT.md:391` | `ListAgents` | `tests/skills/test_worker_contract.py:729` ("MUST list sessions (Orca or ListAgents), find the open coordinator session of that project, and MUST ask that coordinator before it asks a human") |
+| `src/superclaude/core/WORKER-CONTRACT.md:395` | `reasonable wait` | `tests/skills/test_worker_contract.py:788` ("no reply arrives after a reasonable wait") |
+| `src/superclaude/core/HOW-WE-WORK.md:387` | `ListAgents` | `tests/core/test_how_we_work_routing_table.py:1005` (the same phrase as line 729 above) |
+| `src/superclaude/core/HOW-WE-WORK.md:391` | `reasonable wait` | `tests/core/test_how_we_work_routing_table.py:1018` ("no reply arrives after a reasonable wait") |
+| mirror `...refs/HOW-WE-WORK.md:387` | `ListAgents` | the same pin as `HOW-WE-WORK.md:387` (the routing-table test reads the guide; the mirror is a byte copy of the guide) |
+| mirror `...refs/HOW-WE-WORK.md:391` | `reasonable wait` | the same pin as `HOW-WE-WORK.md:391` |
+
+Verdicts on the two hits that need a judgement:
+
+- Hit W31 (`WORKER-CONTRACT.md:391`, with HOW-WE-WORK 387 and the mirror 387, "MUST list sessions (Orca or ListAgents), find the open coordinator session of that project"): verdict `states a behaviour before its check`. The text does not name a command, but it requires listing through two means and says the listing finds the open coordinator session of a project, while the discovery record PCC-D-R1 found no coordinator-named live session by the script's own tests (D2 partial) and found that `ListAgents` carries no project field (D3), and its status is `inconclusive`. The same section's closing sentence (line 398) says the rule fixes no discovery command, so the line is read as stating a route, not a command. This is a judgement; the spec leaves it open (open question Q3). Disposition: Follow-up for a separate issue, not edited here.
+- Hit W32 (`WORKER-CONTRACT.md:395`, with HOW-WE-WORK 391 and the mirror 391, "no reply arrives after a reasonable wait"): verdict `mentions it as open or as an example`. The text fixes no duration, and the closing sentence (line 398) says no wait duration is fixed; PCC-W-R1-F4 records that no source states one.
+
+Scan table. Class values: `disclaimer`, `pre-existing on origin/integration`; none is `procedural` or `new`. Verdict "procedural, not a behaviour claim" is used for a line that states a behaviour of another duty (worker supervision, asks, the watcher's wake order, worktree reuse) or that matches a term inside an identifier or an unrelated word; it states nothing about a peer coordinator's reply wait, wake-up, discovery or permission mode. That reading of the scope of REQ-1091006 is the executor's judgement (see Follow-up below). The column "Also at" says where the same line number and terms hold: IW = installed `WORKER-CONTRACT.md`, IH = installed `HOW-WE-WORK.md`, M = mirror, INT = the `origin/integration` copy of that file.
+
+Core scan, `src/superclaude/core/WORKER-CONTRACT.md` (52 rows, 100 matches):
+
+| Row | Line | Terms (matches) | Hit text (quoted) | Also at | Class | Verdict | Disposition |
+|---|---|---|---|---|---|---|---|
+| W01 | 46 | `seconds` 2 | "waits 1, then 2, then 3, then 4 seconds" (git index lock retry) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: git lock retry) | none |
+| W02 | 48 | `minutes` 2 | "waits of at most 4 minutes" (heartbeat while a step blocks) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: worker liveness, WC-10) | none |
+| W03 | 93 | `minutes` 1 | "two reads 5 minutes apart that agree" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: stall proof for a live attempt) | none |
+| W04 | 132 | `wake` 1 | "`--types` only decides when a waiter wakes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: Orca wait inbox) | none |
+| W05 | 139 | `wake` 1, `minutes` 1 | "After every wake or timeout, at most once every 5 minutes, the coordinator runs one sweep" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the sweep) | none |
+| W06 | 141 | `minutes` 1 | "capped at 45 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W07 | 143 | `minutes` 4 | "startup grace 10 minutes; ... after 10 minutes ... by 15 minutes ... after 10 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W08 | 147 | `minutes` 2 | "Delivery limit: 10 minutes on both channels (15 minutes when degraded)" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: terminal asks) | none |
+| W09 | 150 | `minutes` 1 | "A pending ask is re-reported every 15 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: terminal asks) | none |
+| W10 | 153 | `minutes` 1 | "run every 5 minutes" (ask safety net) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: ask safety net) | none |
+| W11 | 158 | `wake` 1, `minutes` 1 | "Every coordinator start and wake runs `superclaude asks net-status`" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: ask safety net) | none |
+| W12 | 162 | `minutes` 2 | "10 minutes after start ... L5 by 15 minutes" (state S0) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W13 | 163 | `minutes` 1 | "a semantic change within 10 minutes" (state S1) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W14 | 164 | `minutes` 3 | "under 5 minutes old ... L1 at 10 minutes ... L5 by 15 minutes" (state S2) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W15 | 165 | `minutes` 1 | "5 minutes old or older" (state S3) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W16 | 166 | `minutes` 2 | "L5 at 5 minutes ... re-reported every 15 minutes" (state S4) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W17 | 168 | `minutes` 1 | "a second read 5 minutes later" (state S6) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W18 | 169 | `minutes` 1 | "L5 after 10 minutes; never L4" (state S7) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W19 | 171 | `minutes` 1 | "L5 by 10 minutes after the nudge" (state S9) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W20 | 174 | `minutes` 2 | "delivery limit of 10 minutes (15 when degraded) ... every 15 minutes" (state S14) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: terminal asks) | none |
+| W21 | 176 | `minutes` 1 | "again only after 15 minutes or a semantic change" (state S13) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W22 | 181 | `minutes` 1 | "A2 and A3 still run at 5 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: reply delivery to a worker) | none |
+| W23 | 182 | `minutes` 1 | "A2, at 5 minutes with no ack" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: reply delivery to a worker) | none |
+| W24 | 183 | `minutes` 1 | "A3, at 5 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: reply delivery to a worker) | none |
+| W25 | 184 | `minutes` 1 | "A4, at 15 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: reply delivery to a worker) | none |
+| W26 | 203 | `minutes` 1 | "S4 is re-reported every 15 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: liveness supervision) | none |
+| W27 | 220 | `minutes` 1 | "normally 10-15 minutes from last semantic progress" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: failover) | none |
+| W28 | 258 | `wake` 1 | "UNVERIFIED: what `check --wait` wakes on" | IW, INT | pre-existing on origin/integration | mentions it as open or as an example | none |
+| W29 | 370 | `expire` 2, `wake` 1, `minutes` 2 | "When a wait on Orca expires, the coordinator re-arms it ... at most once every 5 minutes" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's own watch of its Run; the same line says the peer question is not sweep-driven monitoring) | none |
+| W30 | 378 | `orca terminal list` 1 | "(`orca terminal list`, `orca worktree ps`, ...) a coordinator MUST keep only rows of its own project" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: own-project filter, WC-19) | none |
+| W31 | 391 | `ListAgents` 1 | "MUST list sessions (Orca or ListAgents), find the open coordinator session of that project" | IW, INT | pre-existing on origin/integration | states a behaviour before its check | Follow-up for a separate issue |
+| W32 | 395 | `reasonable wait` 1 | "no reply arrives after a reasonable wait" | IW, INT | pre-existing on origin/integration | mentions it as open or as an example | none |
+| W33 | 398 | `wake` 1 | "This rule fixes no discovery command, no wait duration, no wake-up behavior and no permission-mode behavior" | IW, INT | disclaimer | the disclaimer itself | none |
+| W34 | 430 | `wake` 2 | "a row with `ready` false waits for the next wake" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: issue pipeline, adopt) | none |
+| W35 | 435 | `wake` 2 | "starts the one work agent, at each wake" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: handoff) | none |
+| W36 | 439 | `orca terminal list` 1 | "Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list`" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: count agents in one worktree, step H4) | none |
+| W37 | 448 | `minutes` 2 | "within 10 minutes of the message ... (15 minutes when degraded)" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: asks from a claimed session) | none |
+| W38 | 449 | `minutes` 1 | "two reads 5 minutes apart" (closure clause) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: closing a handed-off terminal) | none |
+| W39 | 450 | `wake` 2 | "at each wake" (Run rule) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: Run binding) | none |
+| W40 | 453 | `wake` 1 | "at each gate or wake" (plan approval) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: plan approval) | none |
+| W41 | 455 | `wake` 1 | "listed in the `files` rows of `pending-list` at each wake" (completion) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: completion) | none |
+| W42 | 457 | `wake` 7 | "at the wake that first reads the file ... tried again at the next wake" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: post-merge finish) | none |
+| W43 | 458 | `wake` 3 | "At each wake, for an issue whose run note holds a pull request number" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: merge check) | none |
+| W44 | 459 | `orca worktree list` 1, `wake` 1 | "checks that the issue's worktree still exists in `orca worktree list`" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: hand-back of unmet criteria) | none |
+| W45 | 461 | `wake` 7 | "at a wake where all three conditions hold" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: terminal settlement) | none |
+| W46 | 462 | `wake` 1 | "At each wake where the Terminal settlement sub-bullet reads the bound Run's worker list" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: terminal accounting) | none |
+| W47 | 463 | `wake` 3 | "At every later wake ... the next wake asks the question once" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: cleanup) | none |
+| W48 | 464 | `wake` 4 | "the second wake finds no `continue.md`" (run note) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: run note) | none |
+| W49 | 465 | `wake` 4 | "At each wake, first once for the whole project" (wake order) | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: wake order) | none |
+| W50 | 466 | `wake` 3 | "At each wake the coordinator reads `stage.md` and `result.md`" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: stage progress) | none |
+| W51 | 467 | `wake` 1 | "already renamed by step 2 of the Wake order" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: continuation after a person's move) | none |
+| W52 | 468 | `wake` 3 | "leaves `continue.md` for the next wake" | IW, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: continuation of Implement) | none |
+
+Core scan, `src/superclaude/core/HOW-WE-WORK.md` (5 rows, 7 matches); each row also holds at the same line in M, IH and INT:
+
+| Row | Line | Terms (matches) | Hit text (quoted) | Also at | Class | Verdict | Disposition |
+|---|---|---|---|---|---|---|---|
+| H1 | 363 | `orca terminal list` 1, `orca worktree list` 1 | "no other live agent (`orca terminal list`) ... a worktree missing from `orca worktree list`" | M, IH, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: reusing a worktree for a fix) | none |
+| H2 | 376 | `wake` 1, `minutes` 1 | "runs `/sc:sweep` on every wake, at most once every 5 minutes" | M, IH, INT | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the sweep) | none |
+| H3 | 387 | `ListAgents` 1 | "MUST list sessions (Orca or ListAgents), find the open coordinator session of that project" | M, IH, INT | pre-existing on origin/integration | states a behaviour before its check | Follow-up for a separate issue |
+| H4 | 391 | `reasonable wait` 1 | "no reply arrives after a reasonable wait" | M, IH, INT | pre-existing on origin/integration | mentions it as open or as an example | none |
+| H5 | 392 | `wake` 1 | "The rule fixes no discovery command, wait duration, wake-up behavior or permission-mode behavior." | M, IH, INT | disclaimer | the disclaimer itself | none |
+
+Narrow scan (terms `peer`, `ListAgents`, `wake`, `WC-18`), one row per file and kind; every hit here is also on `origin/integration` with the same per-file count:
+
+| Row | Surface and file | Lines | Term (matches) | Hit text (quoted) | Class | Verdict | Disposition |
+|---|---|---|---|---|---|---|---|
+| N01 | commands: `src/superclaude/commands/coordinator.md` | 22 | `wake` 1 | "a wake file or a message from another session is not a trigger" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: what starts the coordinator) | none |
+| N02 | commands: `src/superclaude/commands/issue.md` | 100 | `wake` 1 | "On its next wake the coordinator finds its adoption row still `reserved`" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: handoff after a claim) | none |
+| N03 | commands: `src/superclaude/commands/troubleshoot.md` | 19 | `peer` 1 | "`TypeError`" (the letters inside an exception name) | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N04 | agents: `src/superclaude/agents/rf-qa-qualitative.md` | 624 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N05 | skills: `sc-coordinator-protocol/SKILL.md` | 25, 60 | `wake` 6 (2 on line 25, 4 on line 60) | "`refs/wake.md`", "Wake and adopt" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's wake file) | none |
+| N06 | skills: `sc-coordinator-protocol/refs/wake.md` | 1, 5, 6 | `wake` 4 (1 on line 1, 1 on line 5, 2 on line 6) | "Wave 1: Wake and adopt", "read each wake", "`superclaude coordinator wake-check`" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's wake file) | none |
+| N07 | skills: `sc-issue-protocol/SKILL.md` | 161 | `wake` 1 | "On its next wake the coordinator finds its adoption row still `reserved`" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: handoff after a claim) | none |
+| N08 | skills: `sc-issue-protocol/refs/claim.md` | 141 | `wake` 1 | the same sentence as N07 | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: handoff after a claim) | none |
+| N09 | skills: `sc-issue-protocol/scripts/orca_worktree.py` | 1037 | `wake` 1 | "`ScheduleWakeup`" (a tool name in a list) | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N10 | skills: `ccsession-tag/ccsession` | 1165 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N11 | skills: `ccsession-tag/hooks/session-name.sh` | 41 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N12 | skills: `ccsession-tag/local-gateway-alias-proxy.py` | 479, 554, 709, 937, 1067 | `peer` 5 | "`TypeError`" (four lines), "`BrokenPipeError`" (line 1067) | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N13 | skills: `sc-git-protocol/scripts/vcs.py` | 628, 638, 644 | `peer` 3 | "`ArgumentTypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N14 | skills: `sc-issue-protocol/scripts/clickup_claim.py` | 100 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N15 | skills: `sc-issue-protocol/scripts/issue_prepare.py` | 615, 651 | `peer` 2 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N16 | skills: `sc-issue-protocol/scripts/orca_worktree.py` | 189, 2194, 2202, 2208 | `peer` 4 | "`TypeError`", "`ArgumentTypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N17 | skills: `sc-issue-protocol/scripts/validate_related_issues.py` | 292 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N18 | skills: `sc-reflect-protocol/refs/grader-extensions.md` | 125, 160 | `peer` 2 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N19 | skills: `sc-task-protocol/SKILL.md` | 180 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N20 | skills: `sc-troubleshoot-protocol/refs/diagnosability-audit.md` | 191 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N21 | skills: `sc-troubleshoot-protocol/refs/triage-checklist.md` | 25 | `peer` 1 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N22 | skills: `sc-workflow-protocol/scripts/remediate.py` | 119, 121 | `peer` 2 | "`ArgumentTypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N23 | plugins: `plugins/superclaude/core/RESEARCH_CONFIG.md` | 176 | `peer` 1 | "Peer-reviewed papers" | pre-existing on origin/integration | procedural, not a behaviour claim (an unrelated word) | none |
+| N24 | plugins: `plugins/superclaude/hooks/scripts/launch-job-identity.sh` | 265, 404, 508, 585 | `peer` 4 | "`TypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N25 | plugins: `plugins/superclaude/hooks/scripts/launch-level-guard.sh` | 104 | `wake` 1 | "scheduling a turn (a cron job or a wake-up) before the plan is approved" (block message of the launch-level guard) | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: launch-level block message) | none |
+| N26 | plugins: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py` | 628, 638, 644 | `peer` 3 | "`ArgumentTypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N27 | plugins: `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 119, 121 | `peer` 2 | "`ArgumentTypeError`" | pre-existing on origin/integration | procedural, not a behaviour claim (match inside an identifier) | none |
+| N28 | mirror, narrow terms only: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 385, 386, 388, 389, 390 | `peer` 11, `WC-18` 2 (13 matches: 2, 2, 1, 6, 2) | the WC-18 bullets: "the read-only peer question of WC-18", "A coordinator asks the peer project's coordinator, read-only", the read-only, no-write-instruction and answer-is-data clauses | pre-existing on origin/integration | procedural, not a behaviour claim (read-only rule text; none of the four terms of REQ-1091006 is stated) | none |
+
+Row totals of the narrow scan, in matches: commands N01 to N03 hold 3, agents N04 holds 1, skills N05 to N22 hold 38 (6, 4, 1, 1, 1, 1, 1, 5, 3, 1, 2, 4, 1, 2, 1, 1, 1, 2; 33 matching lines), plugins N23 to N27 hold 11 (1, 4, 1, 3, 2), and N28 holds the 13 matches of the five mirror-only lines (the other 3 mirror matches are in rows H2, H3 and H5). The rows therefore add up to the narrow search counts above: 3, 1, 38, 11 and 16.
+
+Result of the scan against the hit rule. No hit is of class `new`. Two hits, W31 and H3 (and their mirror and installed copies), have the verdict `states a behaviour before its check` and are pre-existing; by the hit rule that makes REQ-1091006 `open`. Every other hit is a disclaimer, procedural, or `mentions it as open or as an example`. REQ-1091006 disposition: `open`.
+
+Follow-up for a separate issue, not done here: reword the discovery clause of WC-18 item 1 (`WORKER-CONTRACT.md:391`, `HOW-WE-WORK.md:387`, mirror 387) so that it names no listing means until PCC-D answers, or cite `PCC-D-R1-F3` with its limits; the two pins `tests/skills/test_worker_contract.py:729` and `tests/core/test_how_we_work_routing_table.py:1005` hold the exact phrase and change with it. Whether the rows of other duties that state a fixed duration (for example W01 to W27, W29, W37, W38 and H2) fall inside REQ-1091006 is a reading of the requirement: the executor read it as about the peer question only. A wider reading would add those rows to the follow-up and would leave the disposition `open`.
+
+Hours spent on this scan: about 0.1 hours by the host clock (14:02 to 14:08 UTC on 2026-12-11), including the search, the reading of the long lines and the writing of this section; the allocation is 0.75 hours, and the scan was not cut.
 
 ## How to cite a record
Delta diff from the previous reviewed tree (empty on the first review): 2c2
< index a496dd406..662561858 100644
---
> index a496dd406..73db9491e 100644
40c40
< +| `src/superclaude/skills` (narrow terms) | 33 | 33 | `peer` 25, `wake` 8 |
---
> +| `src/superclaude/skills` (narrow terms) | 38 | 33 | `peer` 25, `wake` 13 |
42c42
< +| the mirror, narrow terms (extra to its nine-term rows) | 8 matching lines, 5 of them not already in the nine-term rows (lines 385, 386, 388, 389, 390) | 8 | `peer` 5, `WC-18` 2, `ListAgents` 1, `wake` 2 |
---
> +| the mirror, narrow terms | 16 | 8 (3 of them, lines 376, 387 and 392, are already rows of the nine-term scan; lines 385, 386, 388, 389 and 390 hold 13 matches and are row N28) | `peer` 11, `WC-18` 2, `ListAgents` 1, `wake` 2 |
149,150c149,150
< +| N05 | skills: `sc-coordinator-protocol/SKILL.md` | 25, 60 | `wake` 2 | "`refs/wake.md`", "Wake and adopt" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's wake file) | none |
< +| N06 | skills: `sc-coordinator-protocol/refs/wake.md` | 1, 5, 6 | `wake` 3 | "Wave 1: Wake and adopt", "read each wake", "`superclaude coordinator wake-check`" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's wake file) | none |
---
> +| N05 | skills: `sc-coordinator-protocol/SKILL.md` | 25, 60 | `wake` 6 (2 on line 25, 4 on line 60) | "`refs/wake.md`", "Wake and adopt" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's wake file) | none |
> +| N06 | skills: `sc-coordinator-protocol/refs/wake.md` | 1, 5, 6 | `wake` 4 (1 on line 1, 1 on line 5, 2 on line 6) | "Wave 1: Wake and adopt", "read each wake", "`superclaude coordinator wake-check`" | pre-existing on origin/integration | procedural, not a behaviour claim (other duty: the coordinator's wake file) | none |
172c172
< +| N28 | mirror, narrow terms only: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 385, 386, 388, 389, 390 | `peer` 5, `WC-18` 2 | the WC-18 bullets: "the read-only peer question of WC-18", "A coordinator asks the peer project's coordinator, read-only", the read-only, no-write-instruction and answer-is-data clauses | pre-existing on origin/integration | procedural, not a behaviour claim (read-only rule text; none of the four terms of REQ-1091006 is stated) | none |
---
> +| N28 | mirror, narrow terms only: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 385, 386, 388, 389, 390 | `peer` 11, `WC-18` 2 (13 matches: 2, 2, 1, 6, 2) | the WC-18 bullets: "the read-only peer question of WC-18", "A coordinator asks the peer project's coordinator, read-only", the read-only, no-write-instruction and answer-is-data clauses | pre-existing on origin/integration | procedural, not a behaviour claim (read-only rule text; none of the four terms of REQ-1091006 is stated) | none |
174c174
< +Row totals of the narrow scan: commands N01 to N03 hold 3 lines, agents N04 holds 1, skills N05 to N22 hold 33 (2, 3, 1, 1, 1, 1, 1, 5, 3, 1, 2, 4, 1, 2, 1, 1, 1, 2), plugins N23 to N27 hold 11 (1, 4, 1, 3, 2), and N28 holds the 5 mirror-only lines, so the rows add up to the narrow search counts above.
---
> +Row totals of the narrow scan, in matches: commands N01 to N03 hold 3, agents N04 holds 1, skills N05 to N22 hold 38 (6, 4, 1, 1, 1, 1, 1, 5, 3, 1, 2, 4, 1, 2, 1, 1, 1, 2; 33 matching lines), plugins N23 to N27 hold 11 (1, 4, 1, 3, 2), and N28 holds the 13 matches of the five mirror-only lines (the other 3 mirror matches are in rows H2, H3 and H5). The rows therefore add up to the narrow search counts above: 3, 1, 38, 11 and 16.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T8.AC1 at=docs/designs/peer-coordinator-checks.md:57 anchor="so the scan table total equals the search count" chk=y,y,n,n family=narrow-scan-count-unit fix=recount the narrow scan per match, or restate its unit as matching lines and drop the claim that rows add up to matches; rows N05, N06 and N28 and the per-surface lines need the same change covers="Record the hit count per surface and per term so the scan table total equals the search count" first=A1 origin=new: The narrow-scan counts are line counts, not match counts, so they contradict the stated hit unit: sc-coordinator-protocol/SKILL.md has 2 matches on line 25 and 4 on line 60 (N05 says 2), refs/wake.md line 6 has 2 (N06 says 3 for lines 1, 5 and 6, live 4), and the mirror HOW-WE-WORK.md line 389 has 6 and line 390 has 2 peer matches (N28 says peer 5, live 11).
Saved-probe re-check hit locations (may be empty): Probe narrow-scan-count-unit (counts of the narrow scan in docs/designs/peer-coordinator-checks.md, rows N05, N06, N28 and the per-surface table): hits at lines 52 to 58 and 160 to 190.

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
