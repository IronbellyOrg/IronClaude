560c4920c2c455e468adbb17c8a6da7199fb90c3
Review one task for spec compliance.

Task brief: ## Task 9: Update WORKER-CONTRACT.md and its pins for the implement worker and the resume route

Depends on: Task 8

Edit `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. Requirement UI-32 and the resume repair. Read first: the brief guard (lines 16 to 22), the confirmation definition and the Recording bullet (lines 59 to 65), WC-9 (lines 42 to 47), the Brief layout and slot rules in section 5 (from line 484, slot rules from line 509, the flags table from line 520), the freeze definition and resume rules in "After an `/sc:implement` stop (decision D2)" (lines 341 to 365), the existing test `test_p2_brief_table_rows_and_bullet` (line 1511) and the pins in `tests/skills/test_confirmation_channels.py` (lines 84 to 97, 161 to 163 and 391 to 399).

Contract edits: add a phase sentence next to the P2 sentence in the slot rules (from P4, `/sc:implement` accepts `--unattended` under the same two-copy test; the sentence states the owner's rule, the owner's decision of 2026-11-23 on issue 733, confirmed on 2026-12-14: a review-panel report with verdict PASS and no blocker replaces a person's plan approval, at most 3 reviews, then the owner decides, and the owner's approval authorizes `--unattended` on `/sc:implement` briefs; no live check gates it) (OD-1); add the flags-table row `/sc:implement` with the text "`--unattended --report-dir <dir> --plan-review <stoprule report>`, plus `--plan-only` for a preflight Task, placed before the plan path (flags first); never `--ledger`, `--force`, or `--skip-final-review` on a managed plan; `--waive-plan-review` instead of `--plan-review` only under the waiver rule" (OD-3); state that implement briefs carry no `Plan approval:` line because the panel verdict replaces it, that the coordinator owns the review loop (at most 3 reviews, then the owner) and that every implement `blocked` outcome is reported and never asked under any blocked-gate policy; state the waiver rule (OD-3, confirmed by the owner on 2026-12-14; C-1): only the coordinator passes `--waive-plan-review` in an implement brief, after the owner approved the waiver for that issue in chat or on the dashboard (never from a file); the helper cannot verify that approval, and the text says so; no environment variable, plan field, ledger line, default, previous run or resume `Command:` line enables it, so each run that waives passes the flag again; a worker never adds it itself; and the sentence "the waiver and its approval line are for the coordinator's records; the sweep and the coordinator read `plan_review.waived: true` as not reviewed"; update the row and command counts in the paragraph above the table and the flag-effect bullet (for `/sc:implement`: no commit, push or staging, and a stop is never asked); in the freeze definition make `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` exempt from the freeze (like `E-RESUME-NEEDED`), state that `E-NO-RULING` is not exempt and stays frozen, that an `E-NO-TASKS` record from an unreadable source is not exempt either and that an exempt record never replaces an earlier freezing record as the plan's latest implement contract, add one bullet beside the one at line 337 (the escalation list at line 373 names it) saying that for the three input codes the coordinator fixes the brief in a new Task with a new report directory, at most 2 fixes for the same work, then the person, add one disclosure sentence that the contract text governs dispatch and the sweep label is a report only that still reads these rows as frozen (OD-4 items 6 and 7), and state that the contract is a claim and the ledger is the proof, so the coordinator checks that the ledger's last line parses and the counts match before it admits `succeeded`. Resume route: the resume `Command:` line after a relayed or written Ruling (lines 348 to 355) carries `--unattended`, a new `--report-dir` (WC-6) and the same `--plan-review` report (a run that waives gets `--waive-plan-review` again only when the coordinator passes it in that brief; OD-3), the worker session still records the Ruling lines before the command (line 351), an `E-RESUME-NEEDED` re-run uses a new report directory, the sentence that the resume line "carries `--commit-tasks` when the person's go is recorded" is rewritten because `--commit-tasks` is refused under `--unattended` (line 43; keep the pinned words "never supplies it"), and a resume that completes a task under a Ruling reports `partial`. `/sc:implement` is not added to the never-as-worker list.

Pin edits in `tests/skills/test_worker_contract.py`: extend the brief-table row test so the `/sc:implement` row is required (flags first; names `--plan-review`, `--plan-only`, `--ledger`, `--force`, `--skip-final-review`; no `Plan approval:` line in the row), pin `/sc:implement` as absent from `NEVER_AS_WORKER` and from the never-as-worker term line, pin the freeze exemption of `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` and that `E-NO-RULING` is still frozen (OD-4 item 6), the new coordinator bullet and the disclosure sentence (OD-4 items 6 and 7), the waiver rule sentences (OD-3), the "contract is a claim, ledger is proof" sentence and the flagged resume `Command:` line, update any row or command count the tests assert, and add negative tests that removing each new phrase from a `tmp_path` copy fails (the `_removals` pattern).

Acceptance criteria:
T9.AC1: `WORKER-CONTRACT.md` contains the phase sentence, the `/sc:implement` row with flags first, the `Plan approval:` statement, the updated counts, the freeze exemption of the four codes with `E-NO-RULING` still frozen, the new coordinator bullet and the disclosure sentence (OD-4), the waiver rule (OD-3), the owner's rule of OD-1 in the phase sentence, the claim-versus-proof sentence and the repaired resume text; `/sc:implement` is not in the never-as-worker list; the sentence at line 351 no longer says that `commands/implement.md` has no unattended section.
T9.AC2: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_confirmation_channels.py -q` passes, including the new negative tests, the pins "Ruling relayed" twice, `relay record refused:` twice, "first step of the resume Task", "never supplies it", the line "An `--unattended` run never writes a Ruling line itself.", and the rule that a line naming "coordinator's reply" or "coordinator's relay" carries a negator.
T9.AC3: The three audited lines named in the Constraints are untouched and the write-verb audit in the same file passes with no new classification entry.
Global constraints: - Python and tests run through uv only: `uv run pytest ...`, `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`. No `python -m`, no bare `pip`.
- Edit `src/superclaude/` (source of truth). The `.claude/` copies come only from `make sync-dev`; nothing under `.claude/` is ever staged, and `git add -f` is never used.
- Mirror rule (the existing tests compare source and plugin copies byte for byte at every task, for example `tests/skills/test_implement_commit_option.py` lines 136 to 138 and `tests/skills/test_implement_saved_prompt_rule.py` lines 91 to 93): every task that creates or edits a file that has a counterpart under `plugins/superclaude/` copies that file to the same relative path under `plugins/superclaude/` in the same task. The files are `commands/implement.md`, `skills/sc-implement-protocol/SKILL.md`, `skills/sc-implement-protocol/refs/unattended.md`, `skills/sc-implement-protocol/scripts/unattended_report.py` and `skills/sc-recommend/refs/HOW-WE-WORK.md`. `WORKER-CONTRACT.md` has no plugin copy.
- The mode never commits, pushes, merges, opens a pull request, writes to GitHub, stages anything, writes a `Ruling:` line, clears an archive marker or calls Orca. The session that builds this plan also commits nothing and pushes nothing; the coordinator does every commit, push and pull request and stages `.dev/tasks`.
- Text added to installed primitives (the `## Unattended mode` section, `SKILL.md`, `refs/unattended.md`, `WORKER-CONTRACT.md`) names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path, and names no Orca command (`orca worktree`, `orca terminal`, `orca agent`, `orca orchestration`). It contains no `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`, no line pointer (MF-7: `SKILL.md`, `qa.md`, `ledger.md`, `retry.md` or `managed-workspace.md` followed by `:NN`), and no git or gh write verb phrase (write "stage nothing" and "the coordinator stages").
- Budget and classification rules found in the existing tests: `SKILL.md` stays at or under 230 lines (`SKILL_LINE_CAP`, today 221 lines), so all detail of the unattended run lives in the new on-demand reference `refs/unattended.md` and `SKILL.md` grows by at most 9 lines; no line of `SKILL.md`, `refs/ledger.md`, `refs/managed-workspace.md`, `refs/qa.md` or `refs/retry.md` that this plan adds contains the words `halt`, `halted`, `halting`, `E-HALT-QA`, `E-ARCHIVE-BLOCKED` or `Ruling` (`tests/skills/test_implement_severity_static.py`, `_SITE` at line 296, requires every such line to have a classification entry); `refs/qa.md`, `refs/ledger.md` and `refs/managed-workspace.md` are not edited; `refs/unattended.md` does not mention `/sc:git` or `sc:git-protocol` (`tests/skills/test_implement_commit_rules.py` lines 216 to 253).
- Attended behaviour stays byte-identical: add paragraphs, clauses and one reference file, do not reword existing lines. Three audited lines stay byte-identical: the `SKILL.md` Q2 paragraph line that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md`, and line 36 of `refs/managed-workspace.md`; `tests/skills/test_worker_contract.py` keys its write-verb audit (`deferred:P4` entries) on their exact text.
- Out of scope, do not touch: `src/superclaude/commands/spec-panel-stoprule.md` and `stoprule.py` (issue 734 owns the stoprule unattended mode), the launch-level guard, `src/superclaude/cli/issue_watch/` (including `implement_level_none`), the pipeline worker brief, the retry ladder, severity model, ledger grammar, `archive_workspace.py` and `RETRY_BUDGET`, `/sc:workflow --handoff implement` behaviour, and the documents that still say implement has no unattended mode (`docs/designs/*`, `docs/architecture/*`).
- Verified facts that differ from the issue text: the verifier `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` exists in source and in `plugins/superclaude/`; `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is `True` now (the issue says `False`), so no text added by this plan may claim governed launches are blocked; `UNATTENDED_EXPECT` has 23 entries today.
- Plan decisions taken as defaults and listed for the owner's confirmation in the review report, not as questions to the builder: the resume `Command:` line of a relayed or written Ruling carries `--unattended` (Task 9); the `gate` output keys, check order and the mapping of `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` to `failed` stated in Tasks 2 and 4, the `--exclude-json` input (Task 3) and the helper-only stop token `index-locked` (Task 4) (OD-2).
- Confirmed by the owner on 2026-12-14 (OD-1, OD-2): the owner's decision of 2026-11-23 on issue 733 (a review-panel report with verdict PASS and no blocker replaces a person's plan approval; at most 3 reviews, then the owner decides; the owner's approval authorizes `--unattended` on `/sc:implement` briefs) stands (OD-1; Task 9); the gate runs `stoprule.py check --report <report>` without `--spec` and binds the report to the plan by the helper's own hash test (OD-2; Task 2). The owner also confirmed on 2026-12-14 that a waiver of the review-panel gate exists and that the flag `--waive-plan-review` ships as written in this plan (OD-3; C-1); the waiver text is carried by Tasks 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 and 11 (N6).
- Owner-confirmation list for the debate verdict on pre-plan refusals (OD-4, items 1 to 7, ONE package; the owner ordered the winning verdict used as written, so `--force` gives `blocked`, and on 2026-12-14 confirmed it with "keep the debate's narrower YES"; C-1): the plan departs from `source.md`, which is not edited, in four places: the freeze exemption of `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` (Task 9), `plan_path` and `mode` allowing null before a plan is read, with a null `plan_sha256` and `tasks_total` 0 (UI-07; Tasks 3, 4 and 7), the fixed `--force` question (it departs from UI-10; Task 4), and the refusal of an inline prompt under `--unattended`, which moved from `parse` (the issue acceptance item at `source.md` line 173 said `parse` refuses it) to the clause that `refs/unattended.md` substitutes for the inline-prompt bullet of Wave 0 step 3 (Tasks 1, 4, 7 and 11; N1). Stated limits (OD-4 items 4 and 7): a missing, duplicate or unusable report directory, the flags `--report-dir`, `--plan-review`, `--plan-only` or `--waive-plan-review` without `--unattended`, and a line the scanner cannot finish stay chat-only, so the sweep still sees a silent worker for them and the record does not remove that problem everywhere; the sweep (`src/superclaude/cli/sweep/classify.py`, lines 184 to 190 and 533 to 539) still marks the new `failed` and `blocked` rows as frozen. The coordinator files a follow-up issue for the sweep gap before the pull request merges; the plan builder files nothing, edits no sweep file and writes to GitHub nowhere; there is no Task 9b.
- The issue's live check (a real worker run in a throwaway repository, recorded in the pull request) needs a model run and a coordinator brief. It is not a task of this plan and is run by the coordinator or owner after the build. Until it runs, the model-run acceptance lines (tasks in source order without batches, no review started on a halted plan, `E-NO-AC` before any `start` line) are proved only by text pins and helper fixtures.
Start sha: 560c4920c2c455e468adbb17c8a6da7199fb90c3
Diff against the start snapshot: diff --git aa/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a07695ca5..e8eb9fbf7 100644
--- aa/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -335,20 +335,24 @@ Orca settles a Task on any valid `worker_done` and does not start ready Tasks it
 - `partial`: dependents do not start until the coordinator has read the contract's `report_path` and recorded, in its own run notes, whether the partial deliverable is usable; an unusable one is handled like `failed`.
 - `failed` or `blocked`: dependents do not start; the coordinator retries per WC-6, answers per the worked example below, or reports the failure to the person. Exception: an `/sc:implement` Task follows "After an `/sc:implement` stop" below, because a WC-6 retry of a Ruling-halted plan would start an operator review by automation, which `/sc:implement` forbids (`~/.claude/skills/sc-implement-protocol/refs/qa.md`, "Closed list of interrupts").
 - No contract, and a `worker_done --outcome failed` body that starts `guard refused:`: a brief-guard refusal; nothing ran. The coordinator fixes the brief in a new Task (WC-6), never re-creates it unchanged, and allows at most 2 brief fixes for the same work (3 attempts); a third refusal escalates to the person.
+- An `/sc:implement` contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING` or `E-LEGACY`: the brief named no usable source or carried a banned flag, nothing was read or built, and no plan is frozen (see "After an `/sc:implement` stop" below). The coordinator fixes the brief in a new Task with a new report directory (WC-6), never re-creates it unchanged, and allows at most 2 fixes for the same work (3 attempts); a third refusal escalates to the person.
+- `/sc:implement` `succeeded`: the contract is a claim and the ledger is the proof. Before it admits `succeeded`, the coordinator reads the ledger the contract names, never edits it, and checks that the ledger's last line parses and that the contract's counts match: `tasks_complete` equals the ledger's count of tasks whose latest verdict is `complete`, and equals `tasks_total`; a mismatch is handled as `failed`, never admitted.
 - Every dependent Task is created only after all its inputs have settled and been admitted under the bullets above, with `--deps` naming the Tasks that actually succeeded (an original Task or its replacement). No dependent is created up front on an unsettled input, because every retry is a new Task (WC-6), a dependent created on the old Task stays blocked, and Orca offers no way to re-point it.
 - The coordinator starts only Tasks it created itself. A ready Task it did not create is not started; it is reported to the person with its spec text. In its run notes the coordinator also records each follow-up Task it created because a worker's result showed work that could not be planned before dispatch, with the extra time that cost. This is the evidence decision D5's revisit trigger reads.
 
 ### After an `/sc:implement` stop (decision D2)
 
-1. *Freeze.* A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`. It is also frozen when the ledger's first non-complete task has `halt` or `blocked` as its last record with no eligible Ruling after it. While a plan is frozen:
+1. *Freeze.* A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`. It is also frozen when the ledger's first non-complete task has `halt` or `blocked` as its last record with no eligible Ruling after it. A contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the freeze, like `E-RESUME-NEEDED`, whether it is `failed` or, for a panel FAIL, `blocked`: the first three are written before any plan is read, and the coordinator owns the review loop. The exemption is narrow. `E-NO-RULING` (a brief that passed `--force`) is not exempt and stays frozen, and an `E-NO-TASKS` record from an unreadable source is not exempt either. An exempt record never replaces an earlier freezing record as the plan's latest implement contract: the coordinator skips it when it looks for that contract. While a plan is frozen:
    - The coordinator shows the person the contract and the full halt text, and dispatches no Task for that plan.
    - No Task that writes outside its own report directory is dispatched into the halted worktree.
    - No one runs a git command there that changes HEAD, the index or the working tree. The halted worktree is not merged or removed.
 
-   `E-RESUME-NEEDED` alone may be re-run by the coordinator without the person, as the same command in the same worktree, and only when the ledger shows no freeze.
+   `E-RESUME-NEEDED` alone may be re-run by the coordinator without the person, as the same command in the same worktree, in a new Task with a new report directory (WC-6), and only when the ledger shows no freeze.
+
+   This contract text governs dispatch. The sweep's `frozen` policy label is a report only, and it still reads the exempt rows above as frozen; a coordinator that sees that label on an exempt contract follows the text of this section, not the label.
 2. *Lifting the freeze.* The freeze lifts only when the person's explicit hand-back (a confirmation as WC-3 defines it) is recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state **as well**:
    - "Ruling written" requires the check in item 3 to pass.
-   - "Ruling relayed" (a hand-back that is a relay under WC-3 clause (c); the ledger has no Ruling line yet). The coordinator first checks clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3. It quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task, whose `Command:` line stays `/sc:implement` with no `--unattended` (`commands/implement.md` has no unattended section, so the two-copy preflight adds none); while that Task is unsettled no second recording or resume Task is dispatched. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to check that the relaying coordinator's name is the coordinator that dispatched it, then to build one Ruling line for each halted task the contract names, with the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6), checks conditions (2) to (4) against the ledger plus those candidate lines, and appends the lines only when every check passes. An eligible Ruling already after the latest `halt` or `blocked` record for the same accepted scope is reused, not duplicated; a conflicting, malformed or ambiguous record, or a relay that does not name every halted task the contract names, appends nothing and leaves the task blocked. If any check fails, or ownership is unresolved, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task the relay names is already `complete`, the recording step is skipped and the Command line runs. The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it.
+   - "Ruling relayed" (a hand-back that is a relay under WC-3 clause (c); the ledger has no Ruling line yet). The coordinator first checks clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3. It quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task, whose `Command:` line is the resume line of item 4 (it carries `--unattended`, because `commands/implement.md` now has an `## Unattended mode` section and the two-copy preflight adds the flag); while that Task is unsettled no second recording or resume Task is dispatched. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to check that the relaying coordinator's name is the coordinator that dispatched it, then to build one Ruling line for each halted task the contract names, with the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6), checks conditions (2) to (4) against the ledger plus those candidate lines, and appends the lines only when every check passes. An eligible Ruling already after the latest `halt` or `blocked` record for the same accepted scope is reused, not duplicated; a conflicting, malformed or ambiguous record, or a relay that does not name every halted task the contract names, appends nothing and leaves the task blocked. If any check fails, or ownership is unresolved, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task the relay names is already `complete`, the recording step is skipped and the Command line runs. The resume Command line never carries `--commit-tasks`, because the flag is refused under `--unattended` (WC-9); per-task commits belong to a person's own attended run, and a relayed Ruling never supplies it.
    - "session ended" (after the person ran `/sc:implement` in their own session) requires the halted task to be `complete` and the ledger's last line to parse. The drift baseline is then re-recorded.
 
    After a stop with no halted task (for example `E-ARCHIVE-BLOCKED`), only the person's recorded instruction lifts it. After the hand-back the person makes no further edit in that worktree until the resume Task settles.
@@ -364,13 +368,15 @@ Orca settles a Task on any valid `worker_done` and does not start ready Tasks it
    A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty is unchanged.
 4. *Placement.* The resume Task starts in the halted worktree by selector (`worker-start --worktree path:<absolute worktree path>`), never in a new or child worktree. When the person runs `/sc:implement` themselves, they run it from that same worktree with the same absolute plan path.
 
+   The resume `Command:` line, after a relayed or written Ruling, is `/sc:implement --unattended --report-dir <a new directory, WC-6> --plan-review <the same stoprule report as the halted run> <the same absolute plan path>`. A run that waived the review gets `--waive-plan-review` again only when the coordinator passes it in that brief (the waiver rule in section 5); no earlier line carries it forward. The worker session still records the Ruling lines before it invokes the command, as item 2 says; the command run itself writes none, and a resume that completes a task under a Ruling reports `partial`, never `succeeded`. An `E-RESUME-NEEDED` re-run also uses a new report directory and the same flags.
+
 ### Fan-in rule (several workers, then one merge)
 
 For N input Tasks feeding one merge Task (for example N `/sc:troubleshoot` workers, then `/sc:adversarial --compare`): wait until all N have settled. Admit an input only if its `worker_status` is `succeeded`, or `partial` judged usable as above. Each `blocked` input is answered and re-run as a new Task (WC-6) before the merge, or dropped with the reason recorded; each `failed` input is retried or dropped the same way. The coordinator plans N no larger than the merge command's maximum of 10 inputs; a re-run replaces its input rather than adding one, so the admitted count never exceeds 10. Create the merge Task only when at least 2 inputs are admitted, and list every dropped input and its reason in its brief. With fewer than 2 there is no merge: the coordinator reports the single admitted result, or the failure, to the person.
 
 ### WC-16. Coordinator loop
 
-The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep": polling of every open worker session for asks is a recurring Orca automation that re-creates nothing by memory, and it does not depend on this pass, on a wait that expired, or on one coordinator session staying open. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them. The `/sc:sweep` report holds only the coordinator's own project, because the sweep command reads only the project of its checkout root; a row that still looks foreign is ignored under WC-19.
+The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep": polling of every open worker session for asks is a recurring Orca automation that re-creates nothing by memory, and it does not depend on this pass, on a wait that expired, or on one coordinator session staying open. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, a third refused brief for the same `/sc:implement` input, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them. The `/sc:sweep` report holds only the coordinator's own project, because the sweep command reads only the project of its checkout root; a row that still looks foreign is ignored under WC-19.
 
 ### WC-19. Project scope of every listing
 
@@ -512,10 +518,13 @@ Slot rules:
 - `Local commit:` is `not authorized`, or `authorized` followed by the user's instruction naming a local commit for this Task, quoted word for word (WC-9, decision D4).
 - Put `--unattended` and exactly one report directory on every `Command:` line, for each step and never as a session-wide setting, unless the two-copy test in "Before the first task-create for a command" (section 4) fails for that command. `<report-directory-flag>` in the template is the command's own directory flag where its row in the table below names one (for example `--output <dir>`), else `--report-dir <dir>`; the directory is unique to the Task. The default set is the 13 commands converted in P1 (adversarial, brainstorm, cleanup-audit, graph, impact, init-lite, workflow, analyze, business-panel, design, document, explain, test) until a phase 2 live check passes.
 - From P2 the 10 commands converted in P2 accept `--unattended` too, under the same guard test (auggie-review, cleanup, cli-eval, recommend, research, spec-panel, task, reflect, release-split, troubleshoot). They join the default set only after a phase 2 live check passes; until then the coordinator puts the flag on one of them only when the user's instruction names that command.
-- The flag changes what a command does, so the coordinator reads each report and never treats the flag as free: `/sc:cleanup` skips every approval-required item and lists it as not applied; `/sc:test` ends `succeeded` even when its suite fails (the verdict is in its report); `/sc:research` is forced to `--strategy planning`; `/sc:workflow` skips `--handoff implement`; every push, PR, comment and other outward action is off (WC-9).
+- From P4, `/sc:implement` accepts `--unattended` too, under the same two-copy test. The rule behind it is the owner's decision of 2026-11-23 on issue 733, confirmed on 2026-12-14: a review-panel report with verdict PASS and no blocker replaces a person's plan approval, at most 3 reviews, then the owner decides, and the owner's approval authorizes `--unattended` on `/sc:implement` briefs. No live check gates it.
+- An `/sc:implement` brief carries no `Plan approval:` line, because the panel verdict replaces it (WC-17 still governs the issue pipeline's own plan ask). The coordinator owns the review loop: it has the plan reviewed, passes the report of a PASS as `--plan-review`, revises and re-reviews after a FAIL, and after 3 reviews with open blocking findings takes the question to the owner; `/sc:implement` runs, retries and grades no review. Every `/sc:implement` `blocked` outcome is reported to the coordinator and never asked, under either blocked-gate policy line (WC-3).
+- Waiver rule for `/sc:implement` (the owner confirmed on 2026-12-14 that a waiver of the review-panel gate exists): only the coordinator passes `--waive-plan-review` in an implement brief, and only after the owner approved the waiver for that issue in chat or on the dashboard, never from a file. The helper cannot verify that approval. No environment variable, plan field, ledger line, default, previous run or resume `Command:` line enables the waiver, so each run that waives passes the flag again, and a worker never adds it itself. A waived run that finishes every task ends `partial`, never `succeeded`; the waiver and its approval line are for the coordinator's records; the sweep and the coordinator read `plan_review.waived: true` as not reviewed.
+- The flag changes what a command does, so the coordinator reads each report and never treats the flag as free: `/sc:cleanup` skips every approval-required item and lists it as not applied; `/sc:test` ends `succeeded` even when its suite fails (the verdict is in its report); `/sc:research` is forced to `--strategy planning`; `/sc:workflow` skips `--handoff implement`; `/sc:implement` makes no commit, push or staging, and a stop is never asked; every push, PR, comment and other outward action is off (WC-9).
 - A command is started through its Skill call (WC-7); reading the command file and following it from memory does not satisfy WC-7. A person-in-the-loop run is not a worker: a run that needs a person at a gate belongs in the person's own session.
 
-Flags the brief must pass, for the 10 commands that are ready with brief constraints. Under `--unattended` the brief passes exactly one report directory (`--report-dir <dir>`, or the command's own directory flag where the row names one); `/sc:init-lite` has no directory flag of its own, so it takes `--report-dir`. The table also lists the three P2 commands with a required brief flag (`/sc:auggie-review`, `/sc:cli-eval`, `/sc:spec-panel`), so it has 13 rows.
+Flags the brief must pass, for the 11 commands that are ready with brief constraints (the 10 converted before P4, and `/sc:implement`). Under `--unattended` the brief passes exactly one report directory (`--report-dir <dir>`, or the command's own directory flag where the row names one); `/sc:init-lite` has no directory flag of its own, so it takes `--report-dir`. The table also lists the three P2 commands with a required brief flag (`/sc:auggie-review`, `/sc:cli-eval`, `/sc:spec-panel`), so it has 14 rows.
 
 | Command | Brief must pass |
 |---|---|
@@ -526,6 +535,7 @@ Flags the brief must pass, for the 10 commands that are ready with brief constra
 | `/sc:cli-eval` | `run` with `--suite <name>` and `--output-dir <dir>` (the eval run directory) plus `--report-dir <dir>`; other safety flags as wanted, else the CLI defaults |
 | `/sc:graph` | `status` (the default) with `--output-dir <dir>`; never `init`, which runs only when the user's own message starts with `/sc:graph init` |
 | `/sc:impact` | `--output-dir <dir>` |
+| `/sc:implement` | `--unattended --report-dir <dir> --plan-review <stoprule report>`, plus `--plan-only` for a preflight Task, placed before the plan path (flags first); never `--ledger`, `--force`, or `--skip-final-review` on a managed plan; `--waive-plan-review` instead of `--plan-review` only under the waiver rule |
 | `/sc:init-lite` | `--output <file>` (names the report file); `--report-dir <dir>` |
 | `/sc:reflect` | `--remediate` is allowed under `--unattended` (the headless rule answers it); `--no-promote` when the coordinator owns folder moves |
 | `/sc:release-split` | spec-shaped input; default `--r1-scope`; never `--interactive`; its gates resolve as blocked under `--unattended` |

diff --git aa/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index c37a5576c..bd4f93faf 100644
--- aa/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1491,6 +1491,41 @@ def _p2_bullet(text: str) -> str:
     return bullets[0]
 
 
+_IMPLEMENT_ROW_START = "| `/sc:implement` |"
+# The flags the /sc:implement row names; `--unattended`, `--report-dir` and
+# `--plan-review` must come first, in this order (issue 733, requirement UI-32).
+_IMPLEMENT_ROW_TOKENS = (
+    "--unattended",
+    "--report-dir",
+    "--plan-review",
+    "--plan-only",
+    "--ledger",
+    "--force",
+    "--skip-final-review",
+    "--waive-plan-review",
+)
+
+
+def _implement_row(text: str) -> str:
+    rows = [ln for ln in text.splitlines() if ln.startswith(_IMPLEMENT_ROW_START)]
+    assert len(rows) == 1, f"expected one /sc:implement brief-table row, found {len(rows)}"
+    return rows[0]
+
+
+def _check_implement_row(text: str) -> None:
+    row = _implement_row(text)
+    for tok in _IMPLEMENT_ROW_TOKENS:
+        assert re.search(rf"(?<![\w-]){re.escape(tok)}(?![\w-])", row), (
+            f"the /sc:implement row lacks {tok}"
+        )
+    assert row.index("--unattended") < row.index("--report-dir") < row.index(
+        "--plan-review "
+    ), "the /sc:implement row does not list the flags in order"
+    assert "placed before the plan path (flags first)" in row
+    assert "the waiver rule" in row
+    assert "Plan approval:" not in row, "an implement brief has no Plan approval: line"
+
+
 def _check_p2_brief(text: str) -> None:
     assert "until P2" not in text, "the brief table still says 'until P2'"
     for name in P2_NEW_BRIEF_ROWS:
@@ -1500,6 +1535,7 @@ def _check_p2_brief(text: str) -> None:
     bullet = _p2_bullet(text)
     for name in P2_COMMANDS:
         assert re.search(_name_pattern(name), bullet), f"P2 bullet lacks {name}"
+    _check_implement_row(text)
 
 
 def _check_nested_result_rule(text: str) -> None:
@@ -6272,3 +6308,272 @@ def test_the_kept_copy_rule_names_no_repository_source_path():
     start = text.index("A worker's return contract is kept at admit")
     end = text.index("### Git and GitHub ownership", start)
     assert "src/superclaude" not in text[start:end]
+
+
+# --- /sc:implement as a worker (issue 733, Task 9) -------------------------
+#
+# Each pin is (scope, phrase): the phrase must sit inside its own region of
+# the contract, so the same words elsewhere cannot stand in for it. The
+# negative tests remove one phrase from its region and expect a failure.
+
+_IMPL_SCOPES = {
+    "slot": ("\nSlot rules:\n", None),
+    "freeze": (
+        "### After an `/sc:implement` stop (decision D2)",
+        "\n### Fan-in rule",
+    ),
+    "result": (
+        "### Reading a result before anything depends on it",
+        "\n### After an `/sc:implement` stop",
+    ),
+    "wc16": ("### WC-16. Coordinator loop", "\n### WC-19"),
+}
+
+IMPLEMENT_PINS = (
+    # phase sentence and the owner's rule (OD-1)
+    ("slot", "- From P4, `/sc:implement` accepts `--unattended` too, under the same two-copy test."),
+    ("slot", "the owner's decision of 2026-11-23 on issue 733, confirmed on 2026-12-14"),
+    (
+        "slot",
+        "a review-panel report with verdict PASS and no blocker replaces a person's plan approval, "
+        "at most 3 reviews, then the owner decides, and the owner's approval authorizes "
+        "`--unattended` on `/sc:implement` briefs",
+    ),
+    ("slot", "No live check gates it."),
+    # no Plan approval line, review loop, blocked is never asked
+    (
+        "slot",
+        "An `/sc:implement` brief carries no `Plan approval:` line, because the panel verdict replaces it",
+    ),
+    ("slot", "The coordinator owns the review loop"),
+    ("slot", "after 3 reviews with open blocking findings takes the question to the owner"),
+    (
+        "slot",
+        "Every `/sc:implement` `blocked` outcome is reported to the coordinator and never asked, "
+        "under either blocked-gate policy line (WC-3)",
+    ),
+    # waiver rule (OD-3)
+    ("slot", "only the coordinator passes `--waive-plan-review` in an implement brief"),
+    (
+        "slot",
+        "only after the owner approved the waiver for that issue in chat or on the dashboard, never from a file",
+    ),
+    ("slot", "The helper cannot verify that approval."),
+    (
+        "slot",
+        "No environment variable, plan field, ledger line, default, previous run or resume "
+        "`Command:` line enables the waiver",
+    ),
+    ("slot", "each run that waives passes the flag again, and a worker never adds it itself"),
+    ("slot", "A waived run that finishes every task ends `partial`, never `succeeded`"),
+    (
+        "slot",
+        "the waiver and its approval line are for the coordinator's records; the sweep and the "
+        "coordinator read `plan_review.waived: true` as not reviewed",
+    ),
+    # flag effect and counts
+    ("slot", "`/sc:implement` makes no commit, push or staging, and a stop is never asked"),
+    ("slot", "for the 11 commands that are ready with brief constraints"),
+    ("slot", "so it has 14 rows"),
+    # freeze exemption (OD-4 item 6)
+    (
+        "freeze",
+        "`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the "
+        "freeze, like `E-RESUME-NEEDED`",
+    ),
+    ("freeze", "`E-NO-RULING` (a brief that passed `--force`) is not exempt and stays frozen"),
+    ("freeze", "an `E-NO-TASKS` record from an unreadable source is not exempt either"),
+    (
+        "freeze",
+        "An exempt record never replaces an earlier freezing record as the plan's latest implement contract",
+    ),
+    # disclosure (OD-4 item 7)
+    (
+        "freeze",
+        "This contract text governs dispatch. The sweep's `frozen` policy label is a report only, "
+        "and it still reads the exempt rows above as frozen",
+    ),
+    # resume route
+    (
+        "freeze",
+        "`/sc:implement --unattended --report-dir <a new directory, WC-6> --plan-review "
+        "<the same stoprule report as the halted run> <the same absolute plan path>`",
+    ),
+    (
+        "freeze",
+        "A run that waived the review gets `--waive-plan-review` again only when the coordinator "
+        "passes it in that brief",
+    ),
+    (
+        "freeze",
+        "The worker session still records the Ruling lines before it invokes the command, as item 2 says",
+    ),
+    ("freeze", "a resume that completes a task under a Ruling reports `partial`, never `succeeded`"),
+    ("freeze", "An `E-RESUME-NEEDED` re-run also uses a new report directory and the same flags"),
+    (
+        "freeze",
+        "The resume Command line never carries `--commit-tasks`, because the flag is refused under "
+        "`--unattended` (WC-9)",
+    ),
+    ("freeze", "in a new Task with a new report directory (WC-6), and only when the ledger shows no freeze"),
+    # the new coordinator bullet for the three input codes (OD-4 item 6)
+    (
+        "result",
+        "An `/sc:implement` contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING` or `E-LEGACY`",
+    ),
+    ("result", "nothing was read or built, and no plan is frozen"),
+    (
+        "result",
+        "The coordinator fixes the brief in a new Task with a new report directory (WC-6), never "
+        "re-creates it unchanged, and allows at most 2 fixes for the same work (3 attempts); a "
+        "third refusal escalates to the person.",
+    ),
+    ("wc16", "a third refused brief for the same `/sc:implement` input"),
+    # the contract is a claim, the ledger is the proof
+    ("result", "the contract is a claim and the ledger is the proof"),
+    ("result", "checks that the ledger's last line parses"),
+    (
+        "result",
+        "`tasks_complete` equals the ledger's count of tasks whose latest verdict is `complete`, "
+        "and equals `tasks_total`",
+    ),
+)
+
+# Text the repaired resume route and the converted command must no longer carry.
+IMPLEMENT_ABSENT = (
+    "has no unattended section",
+    "stays `/sc:implement` with no `--unattended`",
+    "carries `--commit-tasks` only when the person's own typed go",
+)
+
+
+def _impl_region(text: str, scope: str) -> tuple:
+    start_marker, end_marker = _IMPL_SCOPES[scope]
+    assert text.count(start_marker) == 1, f"{scope}: start marker not found exactly once"
+    start = text.index(start_marker)
+    end = len(text) if end_marker is None else text.index(end_marker, start)
+    return start, end
+
+
+def _implement_table_rows(text: str) -> list:
+    section = text.split("| Command | Brief must pass |", 1)[1]
+    return [ln for ln in section.splitlines() if re.match(r"^\| `/sc:", ln)]
+
+
+def _check_implement_row_count(text: str) -> None:
+    said = re.search(r"so it has (\d+) rows", text)
+    assert said, "the paragraph above the brief table states no row count"
+    assert int(said.group(1)) == len(_implement_table_rows(text)), (
+        "the stated row count differs from the table"
+    )
+
+
+def _check_implement_not_never_as_worker(text: str) -> None:
+    assert "/sc:implement" not in NEVER_AS_WORKER
+    lines = [ln for ln in text.splitlines() if "**Never-as-worker list**" in ln]
+    assert len(lines) == 1
+    assert "`/sc:implement`" not in lines[0], "/sc:implement is on the never-as-worker list"
+
+
+def _check_implement_worker(text: str) -> None:
+    for scope, phrase in IMPLEMENT_PINS:
+        start, end = _impl_region(text, scope)
+        assert phrase in text[start:end], f"{scope}: missing {phrase!r}"
+    for old in IMPLEMENT_ABSENT:
+        assert old not in text, f"stale text is back: {old!r}"
+    _check_implement_row(text)
+    _check_implement_row_count(text)
+    _check_implement_not_never_as_worker(text)
+
+
+def test_contract_states_the_implement_worker_rules():
+    _check_implement_worker(_contract())
+
+
+def test_the_implement_row_comes_with_the_listed_flags_first():
+    row = _implement_row(_contract())
+    assert row.startswith("| `/sc:implement` | `--unattended --report-dir <dir> --plan-review ")
+    assert "plus `--plan-only` for a preflight Task" in row
+    assert "never `--ledger`, `--force`, or `--skip-final-review` on a managed plan" in row
+    assert "`--waive-plan-review` instead of `--plan-review` only under the waiver rule" in row
+
+
+def test_implement_is_not_on_the_never_as_worker_list():
+    _check_implement_not_never_as_worker(_contract())
+    text = _contract()
+    line = next(ln for ln in text.splitlines() if "**Never-as-worker list**" in ln)
+    broken = text.replace(line, line.replace("`/sc:worktrees`", "`/sc:worktrees`, `/sc:implement`"))
+    assert broken != text
+    with pytest.raises(AssertionError):
+        _check_implement_not_never_as_worker(broken)
+
+
+@pytest.mark.parametrize(
+    ("scope", "phrase"), IMPLEMENT_PINS, ids=[f"{s}:{p[:48]}" for s, p in IMPLEMENT_PINS]
+)
+def test_implement_check_fails_when_a_phrase_is_removed(scope, phrase):
+    text = _contract()
+    _check_implement_worker(text)
+    start, end = _impl_region(text, scope)
+    assert phrase in text[start:end]
+    broken = text[:start] + text[start:end].replace(phrase, "") + text[end:]
+    with pytest.raises(AssertionError):
+        _check_implement_worker(broken)
+
+
+@pytest.mark.parametrize("old", IMPLEMENT_ABSENT)
+def test_implement_check_fails_when_stale_text_returns(old):
+    with pytest.raises(AssertionError):
+        _check_implement_worker(_contract() + "\n" + old + "\n")
+
+
+@pytest.mark.parametrize("tok", _IMPLEMENT_ROW_TOKENS)
+def test_implement_row_check_fails_when_a_flag_is_removed(tok):
+    text = _contract()
+    row = _implement_row(text)
+    broken = text.replace(row, re.sub(rf"(?<![\w-]){re.escape(tok)}(?![\w-])", "", row))
+    assert broken != text
+    with pytest.raises(AssertionError):
+        _check_implement_row(broken)
+
+
+def test_implement_row_check_fails_when_the_row_is_missing_or_has_plan_approval():
+    text = _contract()
+    row = _implement_row(text)
+    with pytest.raises(AssertionError):
+        _check_implement_row(text.replace(row + "\n", ""))
+    with pytest.raises(AssertionError):
+        _check_implement_row(text.replace(row, row[:-2] + "; the brief has a `Plan approval:` line |"))
+    with pytest.raises(AssertionError):
+        _check_p2_brief(text.replace(row + "\n", ""))
+
+
+def test_implement_row_check_fails_when_the_flags_come_out_of_order():
+    text = _contract()
+    row = _implement_row(text)
+    swapped = row.replace("--unattended --report-dir <dir>", "--report-dir <dir> --unattended")
+    assert swapped != row
+    with pytest.raises(AssertionError):
+        _check_implement_row(text.replace(row, swapped))
+
+
+def test_the_stated_row_count_equals_the_table():
+    text = _contract()
+    assert len(_implement_table_rows(text)) == 14
+    _check_implement_row_count(text)
+    with pytest.raises(AssertionError):
+        _check_implement_row_count(text.replace("so it has 14 rows", "so it has 13 rows"))
+    with pytest.raises(AssertionError):
+        _check_implement_row_count(text.replace("so it has 14 rows", "so it has some rows"))
+
+
+def test_the_implement_text_names_no_checkout_path_and_no_orca_command():
+    text = _contract()
+    for scope, _ in IMPLEMENT_PINS:
+        start, end = _impl_region(text, scope)
+        region = text[start:end]
+        assert "src/superclaude/" not in region
+    for _, phrase in IMPLEMENT_PINS:
+        assert "src/superclaude/" not in phrase
+        assert not _ORCA_NAME_RE.search(phrase)
+        assert not WRITE_VERB_RE.search(phrase)


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests/skills/test_confirmation_channels.py pins the freeze and relay text of WORKER-CONTRACT.md; tests/skills/test_worker_contract.py reads WORKER-CONTRACT.md in many tests (write-verb audit incl. the three audited staging lines); the sweep reads the same contract text only as documentation (src/superclaude/cli/sweep/classify.py still labels the exempt rows frozen, a disclosed gap).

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
