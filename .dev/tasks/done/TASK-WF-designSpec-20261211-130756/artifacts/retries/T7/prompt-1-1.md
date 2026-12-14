0560ff766c5fffa004919d79914a68a43df347ac
Review one task for spec compliance.

Task brief: 
## Task 7: Add the optional part (c) to `docs/designs/peer-coordinator-real-prompt-check.md`

Depends on: Task 2, Task 3

Covers: REQ-1091005

Add finding R6 to the first record of `docs/designs/peer-coordinator-real-prompt-check.md` (merged requirements 3.5 step 6). From the samples of the discovery record written by Task 2 take this project's coordinator worktree row and terminal title row, and word the result "consistent with script-made; receipt not shown" when the row is a worktree named `Coordinator`, or record that the coordinator sits under another `ORCH-` or `COORD-` name (possibly person-opened, which `coordinator-ensure` leaves alone at lines 69-77). R6 stays `inconclusive` unless a source proves receipt; no transcript is read and no other project's row is used. R6 is outside the status rule: record its status beside it and never let it change R1 to R5. Set the `Status` of the file from R1 to R5 only, and record the line drift note if Task 3 left it pending.

Acceptance criteria:
- T7.AC1: The real-prompt file holds finding R6 with class, the wording "consistent with script-made; receipt not shown" or the alternative above, and its own status beside it.
- T7.AC2: The file `Status` and `Latest record` fields are final and follow R1 to R5 only; R6 does not block or change them.
- T7.AC3: No session was started and no transcript was read, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: 0560ff766c5fffa004919d79914a68a43df347ac
Diff against the start snapshot: 
diff --git a/tmp/ic1091-old/peer-coordinator-real-prompt-check.md b/docs/designs/peer-coordinator-real-prompt-check.md
index 5b2a05433..bd13d0e20 100644
--- a/tmp/ic1091-old/peer-coordinator-real-prompt-check.md
+++ b/docs/designs/peer-coordinator-real-prompt-check.md
@@ -1,6 +1,6 @@
 # Peer coordinator real prompt check (PCC-R)
 
-Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; read the installed worker contract (host path) with the Read tool, compared two parts of it with the local ref `origin/integration`, and rendered the coordinator launch prompt by hand without launching anything.
+Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; read the installed worker contract (host path) with the Read tool, compared two parts of it with the local ref `origin/integration`, and rendered the coordinator launch prompt by hand without launching anything; the optional part (c), finding R6, was added later from the samples of the discovery record `docs/designs/peer-coordinator-discovery-check.md` without a new listing.
 
 | Field | Value |
 |---|---|
@@ -27,7 +27,7 @@ After image pickup, does the installed contract hold WC-18 and the opening sente
 - Executor: worker (a session started by the issue claim script at launch level full; no personal name)
 - Reason for this record: first record
 - Environment: Orca version 1.4.245-aidev02.5fa1a6608658; mtime of ~/.claude/WORKER-CONTRACT.md not visible (a Bash text that names that path is blocked by the launch-level guard, so no `stat` was run; context only); mtime of /usr/local/bin/coordinator-ensure 2026-12-09 22:19:34 UTC (host path); git commit of WORKER-CONTRACT.md ecea0ba3a (`src/superclaude/core/WORKER-CONTRACT.md`, last commit touching it in this worktree); executor session mode bypassPermissions (the session-context line of the prompt hook shows `mode=bypassPermissions`)
-- Method: (1) Read `~/.claude/WORKER-CONTRACT.md` (host path) with the Read tool and the Grep tool and recorded the `### WC-18` heading, the `### Issue pipeline duties` heading and its opening sentence with their line numbers (R1, R2). (2) Took the local ref `origin/integration` without a fetch: `git rev-parse origin/integration`, `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md` into a temporary file, `git rev-list --count HEAD..origin/integration`. (3) Compared the two parts exactly (R3): copied the installed lines 387 to 412 and 424 to 426 from the Read output into a temporary file with the Write tool, extracted the same line ranges from the `origin/integration` text and from this worktree's copy with `sed -n`, and compared the three extracts with `diff` and `sha256sum`. (4) Compared this worktree's copy with the `origin/integration` text as a whole file with `diff`, and the installed file with both by line count (Grep count), by the four heading lines and by lines 102 and 103. (5) Read `PROMPT_TEMPLATE` at lines 38 to 42 of `/usr/local/bin/coordinator-ensure` (host path) with the Read tool, copied lines 39 to 41 verbatim into the record, and replaced each `{repo}` by the literal name `IronClaude` by hand, mirroring line 79 (R4). No `orca repo list` was called. (6) Checked the four items of R5 on the rendered text. (7) Read `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` for the earlier line numbers of the prompt.
+- Method: (1) Read `~/.claude/WORKER-CONTRACT.md` (host path) with the Read tool and the Grep tool and recorded the `### WC-18` heading, the `### Issue pipeline duties` heading and its opening sentence with their line numbers (R1, R2). (2) Took the local ref `origin/integration` without a fetch: `git rev-parse origin/integration`, `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md` into a temporary file, `git rev-list --count HEAD..origin/integration`. (3) Compared the two parts exactly (R3): copied the installed lines 387 to 412 and 424 to 426 from the Read output into a temporary file with the Write tool, extracted the same line ranges from the `origin/integration` text and from this worktree's copy with `sed -n`, and compared the three extracts with `diff` and `sha256sum`. (4) Compared this worktree's copy with the `origin/integration` text as a whole file with `diff`, and the installed file with both by line count (Grep count), by the four heading lines and by lines 102 and 103. (5) Read `PROMPT_TEMPLATE` at lines 38 to 42 of `/usr/local/bin/coordinator-ensure` (host path) with the Read tool, copied lines 39 to 41 verbatim into the record, and replaced each `{repo}` by the literal name `IronClaude` by hand, mirroring line 79 (R4). No `orca repo list` was called. (6) Checked the four items of R5 on the rendered text. (7) Read `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` for the earlier line numbers of the prompt. (8) Added R6 later (about 14:05 UTC): took this project's coordinator worktree row and terminal title rows from the three samples of the discovery record (`docs/designs/peer-coordinator-discovery-check.md` lines 57 to 76, source S8), without a new listing, a transcript or another project's row.
 - Action ledger: files read: `~/.claude/WORKER-CONTRACT.md` (host path; lines 385 to 428 and 102 to 103, plus a heading and line-count search), `/usr/local/bin/coordinator-ensure` (host path; lines 36 to 43 and 78 to 80), `src/superclaude/core/WORKER-CONTRACT.md` (by `sed -n` and `diff`), `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` (lines 1 to 30); commands run: `git rev-parse origin/integration`, `git rev-parse --short origin/integration`, `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md`, `git rev-list --count HEAD..origin/integration`, `git diff --stat HEAD origin/integration -- src/superclaude/core/WORKER-CONTRACT.md`, `sed -n`, `diff`, `grep -n`, `wc -l`, `sha256sum` on the repository copy and the temporary files; no earlier record of this check exists.
 
 #### Operations not performed
@@ -45,6 +45,7 @@ No session or coordinator was started and no message was sent. `/usr/local/bin/c
 | S5 | `/usr/local/bin/coordinator-ensure` (host path) | `PROMPT_TEMPLATE` heredoc | 38-42 (prompt lines 39-41) | 2026-12-11 13:38 | code read | R4 and R5: the launch prompt text; line 79 is the substitution |
 | S6 | `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` | "Update after archive (2026-12-02), relayed by the owner" | 11 | 2026-12-11 13:38 | relayed claim | the earlier line numbers of the prompt (33 to 38); proves only that it was reported |
 | S7 | `git`, `sed`, `diff`, `sha256sum` output (temporary files outside the repository) | the extracts of lines 387 to 412 and 424 to 426 | none | 2026-12-11 13:37 | live capture | R3: the three extracts have the same sha256, c7ea1307400f44c1edc87173e7356c0a4a57ce48661d3240aa8c376ddbccccac; whole-file `diff` of the worktree copy against the integration text |
+| S8 | `docs/designs/peer-coordinator-discovery-check.md` (PCC-D-R1, this repository) | "Samples" table and "This project's matching rows" table | 57-76 | 2026-12-11 14:05 | code read | R6: this project's worktree row (`Coordinator`, path, branch) and its three terminal title rows, identical in all three samples of PCC-D-R1 |
 
 Installed lines (R1 and R2), as read:
 
@@ -88,6 +89,9 @@ Standing owner authorization (recorded 2026-11-18, IronClaude requirement R17):
 | PCC-R-R1-F3 | R3 | The installed WC-18 section (lines 387 to 412) and the installed opening sentence of "Issue pipeline duties" (lines 424 to 426) are identical to the same lines of `origin/integration` (commit b4417681b): the extracts have the same sha256. A whole-file difference exists between this worktree's copy and `origin/integration` at lines 102 and 103, outside both parts; the installed lines 102 and 103 have the worktree copy's wording. The comparison proves content, not the image build identity and not receipt by a running coordinator. | observed | S1, S2, S3, S4, S7 |
 | PCC-R-R1-F4 | R4 | The launch prompt is the three lines 39 to 41 of the `PROMPT_TEMPLATE` heredoc of the installed `coordinator-ensure`; rendered with `IronClaude` it is the second text block above. It holds no secret. | observed | S5 |
 | PCC-R-R1-F5 | R5 | Static real-prompt check, no launch: (a) the rendered text contains the substring `Issue pipeline duties`; (b) the pointer "section 4" resolves, because the heading `### Issue pipeline duties` is at line 424 inside section 4 (`## 4. Coordinator rules` at line 81, `## 5. Coordinator brief template` at line 481); (c) the rendered text does not name WC-18 itself (zero occurrences in lines 39 to 41), so WC-18 reaches the coordinator through the sentence at line 426; (d) the prompt tells the coordinator to read `~/.claude/WORKER-CONTRACT.md`, the path this check read. Not established: that a launched coordinator received this text, any wrapper text Orca or the launcher adds around the prompt, and that Orca holds the project under the name `IronClaude`. | observed | S1, S2, S5 |
+| PCC-R-R1-F6 | R6 (optional part (c)) | Consistent with script-made; receipt not shown. This project's coordinator worktree is a worktree named `Coordinator` at `/home/coder/workspaces/worktrees/IronClaude/Coordinator` on the branch `refs/heads/Coordinator`, the name the script gives its own worktree (the launch prompt line "This worktree is named Coordinator and is on the Coordinator branch", S5), with three live Claude terminals in it in all three samples (S8). No row carries the name `ORCH-` or `COORD-` that the launch prompt asks the session to take, so the rename in the prompt is not shown to have taken effect. A person could also have opened a coordinator in a worktree of that name, and the script leaves a person-opened one alone (the name tests of `coordinator-ensure`, lines 58 to 77, as recorded in source S1 of PCC-D-R1; not re-read here), so the rows do not prove that the script made it or that a coordinator received the launch prompt. R6 status: inconclusive. | unverified | S5, S8 |
+
+R6 status, beside its finding: inconclusive. R6 is outside the status rule of this file: the `Status` and `Latest record` fields follow R1 to R5 only, and R6 does not change them.
 
 #### Result
 
@@ -104,10 +108,11 @@ Line drift of the prompt, anchor `PROMPT_TEMPLATE`: the earlier record (relayed,
 - (R4, R5): the rendered text is a template substitution done by hand, not a captured launched prompt; wrapper text added by Orca or the session launcher around `--prompt` is not shown.
 - (R4): the script is host text owned by the Coder template; whether the Coder repository copy is the same is open question Q5 of the requirements.
 - (R3): the earlier line numbers (S6) are a relayed claim and prove only that they were reported.
+- (R6): the rows are those of the three samples of PCC-D-R1 (13:15 to 13:26 UTC); no new listing was run for R6, no transcript was read and no other project's row was used. A worktree named `Coordinator` with live terminals matches a script-made coordinator and also a person-opened one, and no source read shows that a session received the launch prompt.
 
 #### Status
 
-answered. All of R1 to R5 are observed; R6, the optional part (c), is not part of this status and is added to this record by a later task.
+answered. All of R1 to R5 are observed. R6, the optional part (c), is recorded as finding PCC-R-R1-F6 with its own status, inconclusive; it is not part of this status and does not change it.
 
 #### Follow-up
 
@@ -129,4 +134,4 @@ stat -c %y /usr/local/bin/coordinator-ensure                      # 2026-12-09 2
 
 #### Amendments
 
-none
+2026-12-11 about 14:05 UTC: finding PCC-R-R1-F6 (R6) and source S8 were added to this record; R1 to R5, `Status` and `Latest record` are unchanged.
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
