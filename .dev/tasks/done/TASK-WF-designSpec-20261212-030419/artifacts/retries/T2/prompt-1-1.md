c2441443c09771c94cdcd13034131b10d919ae19
Review one task for spec compliance.

Task brief: ## Task 2: Edit the freeze procedure so a relayed Ruling is recorded by the designated resume Task

Covers: REQ-1078001

File: `src/superclaude/core/WORKER-CONTRACT.md`, section "After an `/sc:implement` stop (decision D2)" (starts near line 341). Four edits; the four strings pinned by `tests/skills/test_worker_contract.py` (`*Freeze.* A plan is frozen when`, `*Lifting the freeze.* The freeze lifts only when`, `dispatches only if all of the following hold`, `*Placement.* The resume Task starts in the halted worktree by selector`) must stay present. Item 1 (the freeze) is not edited.

First edit, the introduction of item 2 (line 349): replace `is recorded in the coordinator's run notes **and** the ledger shows the matching state:` with:

> is recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state **as well**:

Second edit: insert a new sub-bullet between the sub-bullet `"Ruling written" requires the check in item 3 to pass.` and the sub-bullet `"session ended" ...`, with the same three-space indent as its neighbours:

> - "Ruling relayed" (a hand-back that is a relay under WC-3 clause (c); the ledger has no Ruling line yet). The coordinator first checks clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3. It quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task, whose `Command:` line stays `/sc:implement` with no `--unattended` (`commands/implement.md` has no unattended section, so the two-copy preflight adds none); while that Task is unsettled no second recording or resume Task is dispatched. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to check that the relaying coordinator's name is the coordinator that dispatched it, then to build one Ruling line for each halted task the contract names, with the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6), checks conditions (2) to (4) against the ledger plus those candidate lines, and appends the lines only when every check passes. An eligible Ruling already after the latest `halt` or `blocked` record for the same accepted scope is reused, not duplicated; a conflicting, malformed or ambiguous record, or a relay that does not name every halted task the contract names, appends nothing and leaves the task blocked. If any check fails, or ownership is unresolved, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task the relay names is already `complete`, the recording step is skipped and the Command line runs. The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it.

Third edit, the failure sentence of item 3 (line 354): replace `On any failure it tells the person which condition failed and sends them to run `/sc:implement` in their own session.` (the backticks around `/sc:implement` stay as in the file) with:

> On any failure it tells the person which condition failed and keeps the freeze; it sends them to run `/sc:implement` in their own session only when condition (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), and a relay alone is never a reason to ask for a second confirmation.

Fourth edit: after the line of condition (7) (`The resume brief has no --force.`), add a blank line and then a paragraph indented three spaces, the same way the paragraph after item 2's list is written:

> A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty is unchanged.

Acceptance criteria:
- T2.AC1: `src/superclaude/core/WORKER-CONTRACT.md` contains the strings `"Ruling relayed"`, `first step of the resume Task`, `relay record refused:` and `never supplies it`, and the item 2 introduction no longer says that the ledger must always show the matching state.
- T2.AC2: The coordinator never writes the Ruling line and never edits the implement ledger of the frozen plan in the new text; the designated resume Task records the line as its first step, builds it from the person's quoted words, exact scope, date and the relaying coordinator's name in the `<what>` field, and appends nothing and sends `worker_done --outcome failed` when any check fails, so a worker that is halted for a Ruling no longer needs the owner to type into its own session when the relay is valid.
- T2.AC3: The item 3 failure sentence keeps the freeze and sends the person to their own session only for conditions (1), (5), (6) or (7) or a relay that does not meet clause (c).
- T2.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes, so the four pinned freeze strings are intact, and the numbered items 1 and 4 (*Freeze.* and *Placement.*) of the section keep their existing text.
Global constraints: ## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.
Start sha: c2441443c09771c94cdcd13034131b10d919ae19
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a3295438f..901f790f4 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -346,12 +346,13 @@ Orca settles a Task on any valid `worker_done` and does not start ready Tasks it
    - No one runs a git command there that changes HEAD, the index or the working tree. The halted worktree is not merged or removed.
 
    `E-RESUME-NEEDED` alone may be re-run by the coordinator without the person, as the same command in the same worktree, and only when the ledger shows no freeze.
-2. *Lifting the freeze.* The freeze lifts only when the person's explicit hand-back (a confirmation as WC-3 defines it) is recorded in the coordinator's run notes **and** the ledger shows the matching state:
+2. *Lifting the freeze.* The freeze lifts only when the person's explicit hand-back (a confirmation as WC-3 defines it) is recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state **as well**:
    - "Ruling written" requires the check in item 3 to pass.
+   - "Ruling relayed" (a hand-back that is a relay under WC-3 clause (c); the ledger has no Ruling line yet). The coordinator first checks clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3. It quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task, whose `Command:` line stays `/sc:implement` with no `--unattended` (`commands/implement.md` has no unattended section, so the two-copy preflight adds none); while that Task is unsettled no second recording or resume Task is dispatched. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to check that the relaying coordinator's name is the coordinator that dispatched it, then to build one Ruling line for each halted task the contract names, with the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6), checks conditions (2) to (4) against the ledger plus those candidate lines, and appends the lines only when every check passes. An eligible Ruling already after the latest `halt` or `blocked` record for the same accepted scope is reused, not duplicated; a conflicting, malformed or ambiguous record, or a relay that does not name every halted task the contract names, appends nothing and leaves the task blocked. If any check fails, or ownership is unresolved, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task the relay names is already `complete`, the recording step is skipped and the Command line runs. The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it.
    - "session ended" (after the person ran `/sc:implement` in their own session) requires the halted task to be `complete` and the ledger's last line to parse. The drift baseline is then re-recorded.
 
    After a stop with no halted task (for example `E-ARCHIVE-BLOCKED`), only the person's recorded instruction lifts it. After the hand-back the person makes no further edit in that worktree until the resume Task settles.
-3. *Check before a resume Task after "Ruling written".* The coordinator reads the ledger and the worktree, never edits either, and dispatches only if all of the following hold. On any failure it tells the person which condition failed and sends them to run `/sc:implement` in their own session.
+3. *Check before a resume Task after "Ruling written".* The coordinator reads the ledger and the worktree, never edits either, and dispatches only if all of the following hold. On any failure it tells the person which condition failed and keeps the freeze; it sends them to run `/sc:implement` in their own session only when condition (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), and a relay alone is never a reason to ask for a second confirmation.
    - (1) The worker has settled (WC-6).
    - (2) After the later of the halted task's latest `halt` and latest `blocked` record, the only new lines are one Ruling line per halted task named in the contract. Each line has that task's id, ends in `\n` with no `\r`, and matches the Ruling line regex in `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.
    - (3) No field is blank, whitespace-only, punctuation-only or an angle-bracket placeholder, and the line has exactly two ` — ` separators.
@@ -359,6 +360,8 @@ Orca settles a Task on any valid `worker_done` and does not start ready Tasks it
    - (5) No `halt` after the task's latest `start` has `reason=dispute`; and the latest `halt` reason is not `no-evidence`, `no-snapshot` or `head-moved`.
    - (6) `HEAD` equals `<retries>/T<id>/q0-head`, and the paths in the `files=` field of the latest `blocked` line are unchanged against the tree its review graded. A missing `q0-head` or graded tree fails this condition.
    - (7) The resume brief has no `--force`.
+
+   A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty is unchanged.
 4. *Placement.* The resume Task starts in the halted worktree by selector (`worker-start --worktree path:<absolute worktree path>`), never in a new or child worktree. When the person runs `/sc:implement` themselves, they run it from that same worktree with the same absolute plan path.
 
 ### Fan-in rule (several workers, then one merge)

Codegraph context
index_state: fresh
checked_at: 2026-12-12T03:08:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the edited text is markdown, which the index does not hold; graph:empty). Dependents of the changed text that are not in the touched set: tests/skills/test_worker_contract.py (pins the four freeze strings at lines 549 to 552 and the brief-guard rules; all four strings are still present at WORKER-CONTRACT.md lines 343, 349, 355 and 365), docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 889 to 900 (restate the freeze procedure; lines 892 and 899 now differ from the contract, which the plan handles in Task 6, not here). Both are context only.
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
