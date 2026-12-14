---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-130110
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Record the peer coordinator checks and the real-prompt check (issue 1091)

Source: ./source.md
Goal: Six Markdown files exist in `docs/designs/`: five evidence files (discovery, reply wake-up, permission modes, hook feasibility, real prompt) and one index. Each evidence file records one check with date, method, sources, findings, status (`answered` or `inconclusive`) and limits, and the index maps every requirement to its evidence file, its check status and its disposition (`met` or `open`), carries the rule-text audit and the regression results, and states which pull request line the dispositions allow. No rule text, hook, script or test is changed.

## Constraints

- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.

## Phase 1: Scaffold the evidence set

## Task 1: Create the six evidence-set files with the common skeleton

Create the six files named in Constraints under `docs/designs/` (none exists today). For each of the five check files write the skeleton of Constraints with the sub-question ids of its check: D1 to D3 (discovery), W1 to W4 (reply wake-up), M1 to M4 (permission modes), H1 to H6 (hook feasibility), R1 to R6 (real prompt, R6 optional). Fill `Check id` (`PCC-D`, `PCC-W`, `PCC-M`, `PCC-H`, `PCC-R`), `Acceptance criterion` (the matching REQ identifier from the table in merged requirements section 5.1), `Latest record` (`PCC-<letter>-R1`), `Status` (`inconclusive` until the check task sets it) and `Index` (`docs/designs/peer-coordinator-checks.md`). For the index write the five parts of merged requirements 2.4 in order (grounding line; the `Checks` table with columns id, file, REQ, latest record id, latest record date, `record present`, `check status`, `evidence basis`, `REQ disposition (met or open)`, `remaining blocker`; the acceptance table; the rule-text guard and how-to-cite sections; the regression results section) with one row per check and empty result cells marked `pending` for Task 9 to fill. Pending markers are the only placeholders allowed and each later task removes its own.

Acceptance criteria:
- The six files exist under `docs/designs/` with the exact names of Constraints, each starting with an H1; each of the five check files holds every skeleton heading of merged requirements section 4; the index holds the five parts of 2.4 (checked by reading the files).
- Every check file names the index `docs/designs/peer-coordinator-checks.md`, and the index lists all five check files by exact path.
- No file contains a Markdown link to a retired path, so `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes when run alone with `uv run pytest tests/docs/test_retired_docs_absent.py`.

## Phase 2: Evidence from host and repository files

## Task 2: Record the discovery check in `docs/designs/peer-coordinator-discovery-check.md`

Depends on: Task 1

Covers: REQ-1091001

Fill the first record of the discovery file following merged requirements section 3.1 and its design in `./source.md` section 4.1. Read the naming and selection logic of `/usr/local/bin/coordinator-ensure` (host path, lines 58-77 and the comment at line 24; read as text) and the rows R9, R10 and R17 of `docs/designs/issue-watcher-zero-setup-coder-handoff.md`. Re-read the guard's allowed `orca` forms at `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 623-634 before relying on them (ADJ-1). Confirm from the version-matched orca-cli guide or `--help` that `orca worktree list --json` and `orca terminal list --json` are read-only and record that as a source. Take three samples (spec choice: three) at least 5 minutes apart, each sample running both listings as plain commands with no glob character and no pipe; wait between samples with a background command that only waits and use the gaps for other work; a `Cron*` or `Schedule*` tool is not used (ADJ-4). Reduce each sample by reading: keep this project's matching rows (worktree display name `ORCH-<name>`, `COORD-<name>` or `Coordinator`, worktree path suffix `/Coordinator`, terminal title containing `ORCH-` or `COORD-`) and, for every other project, only counts per name pattern. Mark a row "live" only for a terminal row with `connected` true and `agentIdentity` equal to `claude`. Score each sample on four criteria: the listing exits 0 with `.ok` true and shows this project's coordinator row; the row ties to this project by worktree path; it separates connected from disconnected; the two listings agree for that sample. Write findings D1 (name patterns), D2 (live coordinator-named sessions, "no peer present" recorded as a labelled limit, not an answer) and D3 (which listing is reliable, or "none met it" with the failed criterion), the false-match examples, the sample table with UTC times, the limits (a snapshot; the 5-minute interval is a script comment, not an inspected schedule), and the status by the rule of Constraints. If fewer than three samples can be taken or a listing is blocked, record the captures and the limit "reliability across cron runs not shown" or the verbatim block, and set D3 `inconclusive`.

Acceptance criteria:
- `docs/designs/peer-coordinator-discovery-check.md` holds a record that answers which coordinator names are live and which listing command is reliable, or states exactly which part stays unanswered, and names its evidence file through its `Index` field and the index row.
- Three timestamped samples at least 5 minutes apart appear with per-sample scores, or the record states the reason fewer exist; other projects appear only as counts per name pattern.
- No `orca` command other than `worktree list`, `terminal list` and the read-only confirmation form was run, and the `Operations not performed` section lists the forbidden operations that were not performed.
- The `Status` is `answered` or `inconclusive` by the rule of Constraints, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Task 3: Record image pickup and the rendered launch prompt in `docs/designs/peer-coordinator-real-prompt-check.md`

Depends on: Task 1

Covers: REQ-1091005

Fill parts (a) and (b) of the first record of the real-prompt file following merged requirements section 3.5 and `./source.md` section 4.5; order is fixed, pickup before the prompt result. R1 and R2: read `~/.claude/WORKER-CONTRACT.md` (host path) with the Read tool and record the `### WC-18` heading line, the `### Issue pipeline duties` heading line and its opening sentence, with the file modification time as context only. R3: compare the WC-18 section and the opening sentence of "Issue pipeline duties" of the installed file with the same section and sentence in `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md` using the local ref (no `git fetch`); record "identical" or each differing line; also run a whole-file comparison and record any difference outside those two parts with its line range (on 2026-12-11 the installed file equalled this worktree's copy, 46 commits behind `origin/integration`, and differed from integration at line 102, outside both parts); record the ref's commit hash and the `sha256sum` of each file as identifiers; state that content identity proves content, not the image build identity or receipt by a running coordinator. R4: copy lines 39-41 of the `PROMPT_TEMPLATE` heredoc of `/usr/local/bin/coordinator-ensure` (host path, lines 38-42, anchor `PROMPT_TEMPLATE`) verbatim into a fenced `text` block, then render by hand replacing each `{repo}` with the literal name `IronClaude` (do not call `orca repo list`; line 79 is the substitution). R5: record, each as observed, that the rendered text contains `Issue pipeline duties`, that the pointer "section 4" resolves (the heading sits at line 424 inside section 4, lines 81-480), that the rendered text does not itself name WC-18, and that it tells the coordinator to read `~/.claude/WORKER-CONTRACT.md`; label the result "static real-prompt check, no launch"; a demonstrated mismatch is an answer with the divergent lines quoted, not a pass. Record the line drift of the prompt (lines 33-38 in the 2026-12-02 record at `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` versus lines 38-42 now) with the anchor.

Acceptance criteria:
- `docs/designs/peer-coordinator-real-prompt-check.md` verifies, after image pickup, the installed WC-18, the opening sentence of "Issue pipeline duties" and the rendered launch prompt, and names its evidence file through its `Index` field and the index row.
- Pickup is recorded before the prompt result (line order in the file), by an exact section comparison against `origin/integration`, with whole-file differences recorded and not treated as failure.
- The rendered prompt is shown with `IronClaude` substituted and labelled "static real-prompt check, no launch"; no coordinator or other session was started, and `coordinator-ensure` was not run or sourced.
- R1 to R5 have findings with classes, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Phase 3: Evidence on messaging, permission modes and hooks

## Task 4: Record the reply wake-up check in `docs/designs/peer-coordinator-reply-wakeup-check.md`

Depends on: Task 1

Covers: REQ-1091002

Fill the first record of the wake-up file following merged requirements section 3.2 and `./source.md` section 4.2. Quote, with the date and the name of the tool, the delivery sentences of the messaging tool description shown in this session (queueing, drain at the receiver's next tool round, a busy receiver sees a message only after its current turn ends, `notify_when_idle`) in fenced `text` blocks, source kind "tool description (not in repo)", class `documented`. Read `src/superclaude/core/WORKER-CONTRACT.md` lines 370 and 395 (the re-arm duty and "no reply arrives after a reasonable wait" without a duration). Run a retrospective search with the Grep tool (glob `!**/transcripts/**`) for `cross-session-message` and `Cross-session idle notice` under `.dev/`, excluding `.dev/brainstorms/20261211-peer-coordinator-checks/`, `.dev/issues/1091/`, `.dev/reflect/pre-designSpec-20261211122037/` and this plan package and its superseded original (any `TASK-WF-designSpec-20261211-*` folder under `.dev/tasks/to-do/`, `.dev/tasks/done/` and `.dev/tasks/archive/`; M1) (they quote the phrases; ADJ-2 names the first two), and recording the roots, glob, exclusions and hit counts; a hit that only quotes a tool description or rule text is counted, not cited; enter any trace in an event table (send, queue, arrival, turn start, processing) with timers, human input and unrelated tool rounds as competing triggers; with no hit write "no retrospective observation found". Write the deferred probe as text only: a person opens two own-project sessions, neither a coordinator nor a worker; one sends one harmless text message, first while the receiver is `idle`, then `blocked`, and again with the two sessions in different permission modes; both notices are copied verbatim with times; run by a person through the coordinator on a typed go in chat; not run in this issue, not a condition of `answered`; numbers labelled `spec choice`; it tests own-project sessions, not a peer reply. Write findings W1 (queueing and delivery as documented), W2 (blocked receiver), W3 (idle receiver) and W4 (any stated wait duration; expected none). When W2 or W3 is not `observed` write "queueing is not wake-up" in those words.

Acceptance criteria:
- `docs/designs/peer-coordinator-reply-wakeup-check.md` answers whether a reply wakes a waiting coordinator, separately for a blocked and an idle receiver, or states which part stays unanswered and why, and names its evidence file through its `Index` field and the index row.
- The retrospective search roots, the exclusions and the glob are recorded, and no hit from the excluded folders is cited.
- Queueing and wake-up are never conflated, no wait duration or wake-up guarantee is stated without a source, and the deferred probe is labelled as not run.
- `Status` follows the rule of Constraints, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Task 5: Record the permission-mode check in `docs/designs/peer-coordinator-permission-modes-check.md`

Depends on: Task 4

Covers: REQ-1091003

Fill the first record of the permission-mode file following merged requirements section 3.3 and `./source.md` section 4.3. Step zero: establish which permission modes coordinators run in from read-only sources: `/usr/local/bin/coordinator-ensure` (host path, lines 102-103 and 155; it passes no permission-mode argument), the configured Claude command (read with the Read tool, never through a Bash text containing `.claude/`), and this project's coordinator mode if a read-only source shows it; a mode that cannot be established is recorded as such, and no other project's session is read. Quote the documented sentences on holding, approval and expiry of cross-session messages from the same tool description as Task 4 (fenced `text`, class `documented`). Build the matrix over the six mode names `acceptEdits`, `auto`, `bypassPermissions`, `default`, `dontAsk`, `plan` with rows sender mode and columns receiver mode and the cell vocabulary `documented-held`, `documented-not-held`, `observed-held`, `observed-not-held`, `not-stated`, `untestable`; a relevant pair is one whose receiver mode is in use; other `not-stated` cells are listed by name. Run the same retrospective search as Task 4, with the same roots, glob and exclusions, for `Cross-session delivery notice`, `held` and `expire` (`held` and `expire` only inside files the envelope-phrase search returned). Record approval to receive a message apart from approval to act on it (`src/superclaude/core/WORKER-CONTRACT.md` line 393: a peer message never counts as the human's approval). Write an expiry that no source states as "not stated by any source", never an estimate. Add the permission-mode part of the deferred probe from Task 4's file. Write findings M1 (held across modes and in the same mode), M2 (who approves and where it is shown), M3 (expiry and what the sender sees), M4 (whether a peer question of the WC-18 form behaves differently).

Acceptance criteria:
- `docs/designs/peer-coordinator-permission-modes-check.md` answers how peer questions are held across permission modes, including approval and expiry where applicable, or states which part stays unanswered, and names its evidence file through its `Index` field and the index row.
- The matrix has no empty cell, the modes coordinators run in are established first or recorded as unestablished, and no expiry duration appears without a source. Roots, glob, exclusions and hit counts per term recorded; no excluded or transcript hit cited.
- Approval to receive and approval to act are recorded separately, and no live message test was run.
- `Status` follows the rule of Constraints, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Task 6: Record the hook feasibility and cost check in `docs/designs/peer-coordinator-hook-feasibility-check.md`

Depends on: Task 1

Covers: REQ-1091004

Fill the first record of the hook file following merged requirements section 3.4 and `./source.md` section 4.4; static reading only, no prototype hook. Read `src/superclaude/hooks/hooks.json` lines 115-124 (the PreToolUse matcher includes `SendMessage`, timeout 5), `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 5-7, 100, 195-218, 482, 509 and 900-903 (only a session the claim script launched is governed; the guard classes `SendMessage` as `ESCAPE`; its input parse reads no `SendMessage` field) and `tests/hooks/test_launch_level_guard_registration.py` lines 17-20, 22, 37-41, 68-71, 99-118 and 121-127. Look up the PreToolUse hook input for a messaging tool and whether any hook event sees an incoming cross-session message, through `mcp__litellm__context7-*` or the claude-code-guide agent, and record the source and retrieval date; if the documentation lookup fails or is silent, H2 is `unverified`, the verdict of each dependent point is `unknown` with the lookup recorded, an `unknown` without a cited source is class `unverified`, and `Status` is `inconclusive`. Record both message paths (the `SendMessage` tool and the Bash path through `orca orchestration send` or `ask`), every bypass route a hook on one tool would miss, the guard's stated limit that it does not tell quoted text from commands, and that a coordinator started by `coordinator-ensure` is probably not bound to a launch level (unverified). Give a verdict per enforcement point (`feasible-marker-only`, `not feasible` or `unknown`; `unknown` counts only with a cited source stating the point is not defined). Write five inert example messages in the file, never sent (a clear read-only fact question, an explicit write request, a write request falsely labelled read-only, quoted instructions, an ambiguous request) with whether a marker check and an identity check would accept or reject each. Give the cost per enforcement point: the file list (the guard script and its version line at line 10; `src/superclaude/hooks/hooks.json` and its `plugins/superclaude/hooks/hooks.json` mirror; `tests/hooks/test_launch_level_guard_registration.py`, which pins the Bash registration set, the guard's position and the matcher; `docs/designs/sc-issue-launch-level-hook.md` section 13, whose matcher string the test requires; `src/superclaude/cli/install_hooks.py`, the install path that merges registrations; a new hook test), low and high hours by cost line with the assumption behind each, and runtime calls per message; label it "estimate, not measured" and keep research hours, implementation hours and runtime cost apart.

Acceptance criteria:
- `docs/designs/peer-coordinator-hook-feasibility-check.md` answers hook enforcement feasibility and cost per enforcement point with a verdict word, the file list, hours by cost line and runtime calls per message, and names its evidence file through its `Index` field and the index row.
- Every cited line of the guard, `hooks.json` and the registration test was re-read before citing and carries an anchor, and the five inert examples are present and marked never sent.
- No hook, script or test file was created or changed; a failed documentation lookup is recorded as `unverified` with `Status` `inconclusive`.
- `test_guard_registrations_are_the_same_in_both_trees` in `tests/hooks/test_launch_level_guard_registration.py` is unaffected (no file under `src/` or `plugins/` changed), and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Phase 4: Close the real-prompt record

## Task 7: Add the optional part (c) to `docs/designs/peer-coordinator-real-prompt-check.md`

Depends on: Task 2, Task 3

Covers: REQ-1091005

Add finding R6 to the first record of `docs/designs/peer-coordinator-real-prompt-check.md` (merged requirements 3.5 step 6). From the samples of the discovery record written by Task 2 take this project's coordinator worktree row and terminal title row, and word the result "consistent with script-made; receipt not shown" when the row is a worktree named `Coordinator`, or record that the coordinator sits under another `ORCH-` or `COORD-` name (possibly person-opened, which `coordinator-ensure` leaves alone at lines 69-77). R6 stays `inconclusive` unless a source proves receipt; no transcript is read and no other project's row is used. R6 is outside the status rule: record its status beside it and never let it change R1 to R5. Set the `Status` of the file from R1 to R5 only, and record the line drift note if Task 3 left it pending.

Acceptance criteria:
- The real-prompt file holds finding R6 with class, the wording "consistent with script-made; receipt not shown" or the alternative above, and its own status beside it.
- The file `Status` and `Latest record` fields are final and follow R1 to R5 only; R6 does not block or change them.
- No session was started and no transcript was read, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Phase 5: Rule-text audit

## Task 8: Run the rule-text scan and record it in `docs/designs/peer-coordinator-checks.md`

Depends on: Task 1

Covers: REQ-1091006

Fill the rule-text guard part of the index following merged requirements section 6 (6.1 gate table, 6.2 scan). Write the 6.1 table mapping each term rule text must not state yet (a fixed wait, a wake-up guarantee, a discovery command, permission-mode behaviour) to the check that gates it and the finding ids that must be `observed` or accepted-`documented` first. Run the scan of 6.2 with the Grep tool and the Read tool, never a Bash text containing `.claude/`: on the core surfaces `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and the installed copies under `~/.claude/` (host path) search case-insensitively for the nine terms `wake`, `reasonable wait`, `ListAgents`, `orca terminal list`, `orca worktree list`, `permission mode`, `expire`, `seconds`, `minutes`, with no "peer on the same line" filter; on `src/superclaude/commands`, `src/superclaude/skills`, `src/superclaude/agents` and the rest of `plugins/superclaude/` search `peer`, `ListAgents`, `wake` and `WC-18`. Record the hit count per surface and per term so the scan table total equals the search count. Name the six known hits in the table: `src/superclaude/core/WORKER-CONTRACT.md` lines 391 and 395, `src/superclaude/core/HOW-WE-WORK.md` lines 387 and 391, and the mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` lines 387 and 391, with the test pins `tests/skills/test_worker_contract.py` lines 729 and 788 and `tests/core/test_how_we_work_routing_table.py` lines 1005 and 1018 (re-read before citing). Check that the disclaimer ("fixes no discovery command, wait duration, wake-up behavior or permission-mode behavior") is present exactly once per file at `WORKER-CONTRACT.md` line 398, `HOW-WE-WORK.md` line 392, the mirror line 392 and each installed copy. Classify every hit as `disclaimer`, `pre-existing on origin/integration` (the same hit in `git show origin/integration:<path>`), `procedural` or `new`, with a one-line verdict (`states a behaviour before its check`, `mentions it as open or as an example`, or `procedural, not a behaviour claim`). Record the verdict and reason for `(Orca or ListAgents)` at `WORKER-CONTRACT.md` line 391 and for "no reply arrives after a reasonable wait" at line 395; no hit is edited. Record the actual hours spent (the allocation of 0.75 hours may be exceeded) and do not cut the scan.

Acceptance criteria:
- The index holds the 6.1 gate table and a scan table with one row per hit, the per-surface counts, the six known hits with test pins, and the disclaimer count per file, so that no rule text is shown to state a fixed wait, wake-up guarantee, discovery command or permission-mode behaviour before its check is recorded, or each exception is listed with its verdict.
- Every hit has a class and a verdict; a hit of class `new` is none, or is listed as a failure; a pre-existing hit with the verdict "states a behaviour before its check" is recorded with its test pin and a follow-up note and is not edited.
- No file under `src/`, `plugins/`, `tests/` or the installed `~/.claude/` copies was changed by the scan, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.

## Phase 6: Index, regression results and closing line

## Task 9: Complete `docs/designs/peer-coordinator-checks.md` with statuses, dispositions, the regression gate and the closing line

Depends on: Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

Covers: REQ-1091001, REQ-1091002, REQ-1091003, REQ-1091004, REQ-1091005, REQ-1091006

Complete the index following merged requirements 2.4, 5.1, 6.3 and section 7 and 7.1. Fill the `Checks` table from the five records (latest record id and date, `record present`, `check status`, `evidence basis`, `REQ disposition (met or open)`, `remaining blocker`): a disposition is `met` only for an `answered` check whose reviewer steps V1 to V6 (merged requirements 5.2) pass, and an `inconclusive` check is `open`; the executor never sets `met` on an `inconclusive` record, and six files existing makes no requirement `met`. Fill the acceptance table with each requirement, its evidence file, finding ids and verification. Set the disposition of the rule-text requirement by the hit rule of 6.2 step 6 and record the results of checks C1 to C6 of 6.3 (the diff gate before any commit uses `git status --porcelain` and `git diff --name-only HEAD`; allowed paths are `docs/designs/peer-coordinator-*.md` and `.dev/tasks/`; `.dev/issues/` and `.dev/brainstorms/` are untracked working material). Write the "How to cite a record" paragraph of 2.6. Regression gate (merged requirements section 7): first check with the Glob tool that `.claude/skills`, `.claude/agents` and `.claude/commands` exist in the worktree; if they are absent, record `make verify-sync` as `blocked: dev copies absent in this worktree`, never run `make sync-dev` without an owner answer, and end the run's report with a `DECISION NEEDED:` line asking whether `make sync-dev` may run (it writes only gitignored `.claude/` paths and its output is never staged). Run `uv run pytest` and `make lint` one command per call (and `make verify-sync` when the copies exist) and record per command the UTC start time, the git commit hash, the exact command, the exit code, the last summary line, the duration and `pass`, `fail` or `not run: <reason>`; a non-zero exit is `fail`, a timeout is not a pass, and a failure is investigated by whether a changed file is read by the failing test, fixed when it is, or recorded as `fails independently of this change` when no changed path is read. Keep the full command output under `./artifacts/regression-gate.md` in this package. Add the markdownlint row: run `uv run pre-commit run markdownlint --files <the six files>` only if `uv run pre-commit --version` exits 0, otherwise record `not run: pre-commit not available` (an allowed value). Add the closing section "Closing the issue" (7.1): `Fixes IronbellyOrg/IronClaude#1091` is allowed only when every requirement shows `met`; any `open` disposition requires `Refs IronbellyOrg/IronClaude#1091`; state which line the dispositions of this record allow.

Acceptance criteria:
- `docs/designs/peer-coordinator-checks.md` maps every requirement to its named evidence file with check status, evidence basis, disposition and blocker, and every row agrees with the status string inside the matching evidence file.
- The regression results table holds one row per command with exit code and summary line, a failure is never written as a pass, and the full output sits in `./artifacts/regression-gate.md`; when the dev copies are absent the `make verify-sync` row reads `blocked: dev copies absent in this worktree`.
- The `Closing the issue` section names `Refs IronbellyOrg/IronClaude#1091` unless all six dispositions are `met`, and the rule-text requirement shows its hit-rule disposition with checks C1 to C6 recorded.
- The diff gate shows only `docs/designs/peer-coordinator-*.md` and `.dev/tasks/` paths changed or staged, no file under `src/`, `plugins/`, `tests/` or `.claude/` changed, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` passes.
