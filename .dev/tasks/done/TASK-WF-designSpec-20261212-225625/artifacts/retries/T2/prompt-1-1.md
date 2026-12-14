2a10b75525d265e99d2eb4da9712057ee2a1015f
Review one task for spec compliance.

Task brief: ## Task 2: Fill the tables of phases 1 to 3 (filing, approval, watcher claim)

Depends on: Task 1

Read the sources behind each row at the stamp before writing it, in this order: Today cell, then Label, then Evidence, then the Filed proposal cell (merged spec rule IN-8). Sources: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `refs/prepare.md` and `refs/claim.md`; `src/superclaude/cli/issue_watch/dispatch.py` (`run_sweep`), `launch.py` (`READY_STATUS`, `GOVERNED_LEVELS_ALLOWED`), `predicates.py` (`ALLOWED_STATUSES`), `cycle.py` (`DAY_CAP`, `approver_roles`), `generate.py` (the generated `approver_roles` value); `src/superclaude/cli/issue_pipeline/cli.py` (the verbs `steps-check`, `handoff-mark` and the `route-floor` group); `docs/designs/issue-watcher-status-pipelines.md`; `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` (R38, "Gates that stay manual").

In each of the three phase sections write one table with the seven columns `ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence` and no `|` inside a cell (merged spec rule ST-3a). Use the row inventory in `./source.md` section 4 as the starting set for the rows FIL-01 to FIL-03, APR-01 to APR-04 and CLM-01 to CLM-07. The labels there are proposals: confirm each against its source, apply the labelling rules of merged spec section 6 (LB-1 to LB-11), split a row when two kinds of work share it, and list in a short note under the table any row whose label you are unsure of. Each Step cell names its actor and one glossary piece in bold. Each Evidence cell holds a token from `code`, `design`, `ruling`, `live`, `issue`, `unchecked` plus its citation in the form `path:line` and the symbol, read at the stamp (merged spec rules EV-1 to EV-8). A `manual by design` row cites a ruling the reader can open; a `manual by gap` row names the missing mechanism in one clause and links its filed issue or says `no filed issue`. The `Ready` Status (CLM-05) and the stage-claim check (`steps-check`, in CLM-06) each get their own row.

Covers: REQ-777002, REQ-777003

Acceptance criteria:
- Phase sections 1 to 3 each hold one table with seven cells per data row; ids match `^(FIL|APR|CLM|HND|WRK|MRG|CLS|X)-\d{2}$` and are unique.
- Every data row's Label cell is exactly one of `automatic`, `manual by design`, `manual by gap`; none contains `(`, `/`, `partly` or `until`.
- One row names `Ready` and cites `launch.py` `READY_STATUS`; one row names the stage-claim check and the verb `steps-check`; each has a `built` Today cell and a citation.
- Every `manual by design` row cites R38, a `WC-` rule, a dated standing order with its contract line, or a dated issue comment; every `manual by gap` row has a filed-issue link or `no filed issue`.
- Every `path:line symbol` citation holds its symbol at that line when read with `git show <stamp>:<path>`.
- No Today cell describes a proposal and none uses "ran" or "runs" on a row without a `live` token.

AC ids (in source order):
- T2.AC1: Phase sections 1 to 3 each hold one table with seven cells per data row; ids match `^(FIL|APR|CLM|HND|WRK|MRG|CLS|X)-\d{2}$` and are unique.
- T2.AC2: Every data row's Label cell is exactly one of `automatic`, `manual by design`, `manual by gap`; none contains `(`, `/`, `partly` or `until`.
- T2.AC3: One row names `Ready` and cites `launch.py` `READY_STATUS`; one row names the stage-claim check and the verb `steps-check`; each has a `built` Today cell and a citation.
- T2.AC4: Every `manual by design` row cites R38, a `WC-` rule, a dated standing order with its contract line, or a dated issue comment; every `manual by gap` row has a filed-issue link or `no filed issue`.
- T2.AC5: Every `path:line symbol` citation holds its symbol at that line when read with `git show <stamp>:<path>`.
- T2.AC6: No Today cell describes a proposal and none uses "ran" or "runs" on a row without a `live` token.
Global constraints: ## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.
Start sha: 2a10b75525d265e99d2eb4da9712057ee2a1015f
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
index aa9f7ad8b..2f1c251f3 100644
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
@@ -21,15 +21,55 @@ To be filled by the glossary task of this plan.
 
 ## Phase 1: Filing and setup
 
-To be filled by the phase tables task of this plan.
+A person describes the work and files the issue, then asks for the four setup writes that make the issue ready to be claimed. Those two acts are the person's; the writes themselves are done by a helper. The owner's `Approved` is not part of this phase.
+
+| ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence |
+|---|---|---|---|---|---|---|
+| FIL-01 | A person describes the work and files the issue with `/sc:issue --create`: **issue filing** | manual by design | The command is wired to search for related issues, draft the body and file it with `gh issue create` on the origin repository; the description and the decision to file are the person's. R38 (A) starts work only from an existing issue and names no filing step, so this label rests on design, not on a ruling about filing (listed below as unsure). | PENDING-T5 | PENDING-T5 | design: `src/superclaude/skills/sc-issue-protocol/refs/create.md:112` `gh issue create`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (A) |
+| FIL-02 | A person types `/sc:issue --prepare`, or the agent types it after the owner's own chat yes, to ask for the four setup writes: **issue prepare** | manual by design | The flag counts only when typed that way. It is the person's yes to the four writes and nothing more, never an approval. Owner answer on #773, recorded 2026-12-08: an agent may do the four writes, and setting `Approved` stays a person's step. Built by PR #1203 (merged 2026-12-04) and #1236 (merged 2026-12-08). | PENDING-T5 | PENDING-T5 | ruling: [#773 comment of 2026-12-08](https://github.com/IronbellyOrg/IronClaude/issues/773#issuecomment-7524870801); design: `src/superclaude/skills/sc-issue-protocol/refs/prepare.md:9` `--prepare`; design: `src/superclaude/skills/sc-issue-protocol/refs/prepare.md:73` `typed flag` |
+| FIL-03 | The agent's helper writes the assignee, the trigger label, the Status and the Pipeline: **board fields** | automatic | Once the flag is typed, `prepare` reads first and writes only the difference, so a second call makes no write. It never writes `Approved`, never creates a label or a Project item, and never moves a Status that is neither empty nor Backlog; a refused write is printed as `not set:` and the claim or create goes on. It is wired to claim Wave 3b and create step 6b. | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:865` `prepare`; code: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:505` `sync_issue_side`; code: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:750` `sync_project`; design: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:56` `Wave 3b`; issue: [#773 comment of 2026-12-08](https://github.com/IronbellyOrg/IronClaude/issues/773#issuecomment-7524870801) records one trial on a throw-away issue |
+
+Labels I am unsure of: FIL-01. No tracked ruling names filing as a person's step, so the label rests on the design of the create command; the other reading is `manual by gap`, but then no missing mechanism can be named.
+
+Handoff notes: no handoff in this phase.
 
 ## Phase 2: Approval
 
-To be filled by the phase tables task of this plan.
+Two person acts guard the start of work: the claim approval and the owner's own grant for each issue. Who may approve is a rule kept in two places, the approvers file and the `approver_roles` switch. Plan approval comes later, in Phase 5.
+
+| ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence |
+|---|---|---|---|---|---|---|
+| APR-01 | An approver sets the `Approved` field to Yes on the issue: **claim approval** | manual by design | The watcher counts an approval only when it is the `Approved` field set to Yes by an account the approver rule accepts. R38 keeps the approval and the Project Status as the gate, and prepare never writes `Approved`. | PENDING-T5 | PENDING-T5 | ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `approval label`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (A); code: `src/superclaude/cli/issue_watch/predicates.py:350` `approval_of`; ruling: [#773 comment of 2026-12-08](https://github.com/IronbellyOrg/IronClaude/issues/773#issuecomment-7524870801) |
+| APR-02 | The owner keeps the approvers list, and the `approver_roles` switch decides whether maintain and admin holders also count: **approver rule** | manual by design | Two states, one label. With the switch off (the code default) only accounts on the approvers list approve. With it on (the generated config) maintain and admin holders approve too. Either way a person keeps the list. Role-based approvers were added by PR #1167 (merged 2026-12-03). | PENDING-T5 | PENDING-T5 | code: `src/superclaude/cli/issue_watch/cycle.py:131` `approver_roles`; code: `src/superclaude/cli/issue_watch/cycle.py:323` `roles`; code: `src/superclaude/cli/issue_watch/generate.py:236` `approver_roles`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (A) |
+| APR-03 | The owner turns `approver_roles` on for a host: **approver rule** | manual by design | The code default is off and the closeout comment on #753 of 2026-12-03 says it becomes active only after the rollout checks pass and the owner turns it on. Host fact: on 2026-12-08 the switch was set to on in the IronClaude, Coder and IronOrca configs of one host, and every later cycle ended `cycle_complete`. That fact sets no label. | PENDING-T5 | PENDING-T5 | ruling: [#753 comment of 2026-12-03](https://github.com/IronbellyOrg/IronClaude/issues/753#issuecomment-7386656519); live: [#753 comment of 2026-12-08](https://github.com/IronbellyOrg/IronClaude/issues/753#issuecomment-7525790312) (host fact); code: `src/superclaude/cli/issue_watch/cycle.py:323` `roles` |
+| APR-04 | The owner gives each issue its own grant row before the coordinator acts on it: **per-issue grant** | manual by design | R38 keeps it: each issue still needs its own grant row from the owner. The contract lets `complete` write only under that issue's grant row, and a grant row recorded without a chat, dashboard or relayed confirmation for that exact scope counts as executor-invented approval. | PENDING-T5 | PENDING-T5 | ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `grant row`; design: `src/superclaude/core/WORKER-CONTRACT.md:458` `grant row`; design: `src/superclaude/core/WORKER-CONTRACT.md:65` `grant row` |
+
+Labels I am unsure of: none.
+
+Handoff notes: no handoff in this phase. The claim approval is a consent that stays separate from the plan approval, the grant row and the post-merge consent.
 
 ## Phase 3: Watcher claim
 
-To be filled by the phase tables task of this plan.
+The cron job wakes the watcher, which checks each issue against the gates, records the claim and starts a claim tab. The claim tab checks the issue and its step list. The person's one act here is moving the issue into an acting Status.
+
+| ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence |
+|---|---|---|---|---|---|---|
+| CLM-01 | The cron job starts `issue-watch run-all`, and the **watcher** sweeps every repository and starts the claim of an eligible issue | automatic | `run_sweep` lists the project repositories and starts one decision cycle for each; R38 (B) fixes cron with one dispatcher as the scheduler. Live record, test issue 1230 on 2026-12-08: the host crontab ran `issue-watch run-all` every minute and the 16:45:09Z cycle launched the claim. The record's cron-tick row is Not met, because the coordinator's wake was started by hand. | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_watch/dispatch.py:350` `run_sweep`; design: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (B); live: `docs/designs/issue-watcher-live-test.md:157` `Cron tick` (Not met); live: `docs/designs/issue-watcher-live-test.md:158` `Claim` (Met, with findings) |
+| CLM-02 | The watcher stops claiming after 50 claims in 24 hours: **daily cap** | automatic | `_day_cap_reached` is true at `DAY_CAP` (50) claims inside the 24 hour window, and the cycle then skips with the reason `day_cap`. PR #1015 (merged 2026-12-01) raised the cap from 6 to 50. | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_watch/cycle.py:36` `DAY_CAP`; code: `src/superclaude/cli/issue_watch/cycle.py:1433` `_day_cap_reached`; code: `src/superclaude/cli/issue_watch/record.py:518` `DAY_CAP_WINDOW`; code: `src/superclaude/cli/issue_watch/audit.py:81` `day_cap` |
+| CLM-03 | One switch lets every launch level start: **ship gate** | automatic | `GOVERNED_LEVELS_ALLOWED` is `True` at the stamp, so the levels worktree, full and full submit may launch. The gate is one boolean for all levels. The requirements file still lists it as `False`, and the status-pipelines design gives its line as 48 (see the conflicts section). | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_watch/launch.py:84` `GOVERNED_LEVELS_ALLOWED`; design: `docs/designs/issue-watcher-status-pipelines.md:147` `Ship gate` |
+| CLM-04 | A person moves the issue's Project Status into an acting Status (Research, Spec, Plan, Implement, Debug or Ready): **board fields** | manual by design | Only an issue whose one live Project item has one of those six Statuses acts; any other Status, a new board Status included, does not. R38 keeps the approval and the Project Status as the gate. | PENDING-T5 | PENDING-T5 | ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `Project Status`; code: `src/superclaude/cli/issue_watch/predicates.py:435` `ALLOWED_STATUSES`; design: `docs/designs/issue-watcher-status-pipelines.md:9` `ALLOWED_STATUSES` |
+| CLM-05 | A Ready issue with a Pipeline of Worktree, Full or Full Submit starts a claim without a stage word: **`Ready` Status** | automatic | `READY_STATUS` is the one acting Status with no stage word. The watcher builds `/sc:issue --claim <N> --pipeline <level>`; a Ready item at Pipeline None or empty builds no prompt (`ready_level_none`, a skip). `/sc:recommend` then picks the first steps. Built by PR #1066 (merged 2026-12-02). | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_watch/launch.py:81` `READY_STATUS`; code: `src/superclaude/cli/issue_watch/launch.py:224` `/sc:issue --claim`; design: `docs/designs/issue-watcher-status-pipelines.md:236` `14.11` |
+| CLM-06 | The claim tab checks the step list of every `--stage` claim before it goes on: **stage-claim check** | automatic | Claim Wave 5 step 4b is wired to call `steps-check`, which prints `ok sha256=<hex>` or `refused:<reason>` and writes nothing; a claim without `--stage` is not checked. Built by PR #1130 (merged 2026-12-03). Live record: at adoption on test issue 1230 the same verb printed `refused:next-steps-chain-mismatch`; the contract says report it and do not stop the start, and the cause is unverified. | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:116` `steps-check`; code: `src/superclaude/cli/issue_pipeline/cli.py:302` `steps-check`; live: `docs/designs/issue-watcher-live-test.md:160` `Adoption` (Met, finding 4) |
+| CLM-07 | A claim stuck as `launch_unknown`, or a blocked handoff nobody can settle, waits for a person: **`launch_unknown` claim** | manual by gap | The cycle ends a claim whose launch it cannot read as `launch_unknown`. A handoff written blocked is settled by a person with `handoff-mark --to settled`, and the claim is then repeated by hand. Missing mechanism: nothing settles or re-arms such a claim without a person. Live record: the first decision on test issue 1230 was `launch_unknown` and became `claimed` within 3m59s with no person; the cause is unverified. | PENDING-T5 | PENDING-T5 | code: `src/superclaude/cli/issue_watch/cycle.py:1937` `launch_unknown`; code: `src/superclaude/cli/issue_pipeline/cli.py:339` `handoff-mark`; design: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:120` `W-NEXT-STEPS-INVALID`; issue: [#984](https://github.com/IronbellyOrg/IronClaude/issues/984), [#985](https://github.com/IronbellyOrg/IronClaude/issues/985), [#999](https://github.com/IronbellyOrg/IronClaude/issues/999); live: `docs/designs/issue-watcher-live-test.md:158` `Claim` |
+| CLM-08 | The claim tab stops while an issue that blocks this one is open: **blocked-by check** | automatic | Claim Wave 2 step 5 reads the blocked-by list before the first write; an open blocker stops the claim with `E-BLOCKED`. If the read cannot be made, the claim goes on and prints `Blocker check: could not run`. Built by PR #850 (merged 2026-11-25). | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:46` `Blocker check` |
+| CLM-09 | The claim tab checks the issue against today's code and writes the accuracy check and the summary: **claim tab** | automatic | Claim Wave 4 is wired to spawn a worker that checks each concrete claim of the issue against the code and writes `accuracy-check.md` and `issue-summary.md`; Wave 6 posts both as comments. A person reads them but no person acts for this step. | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:60` `Wave 4` |
+| CLM-10 | The claim tab adds the effort and complexity estimate to the summary: **claim estimate** | automatic | Step 4b of Wave 4 is wired to an estimate job that adds the marked estimate block; it never stops the claim, and a failed estimate is recorded as the basis `estimate job: <cause>`. Built by PR #1181 (merged 2026-12-04). | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:70` `Step 4b` |
+| CLM-11 | The claim tab checks that brainstorm and design come before the build steps: **route floor** | automatic | Claim Wave 5 step 4a is wired to call `route-floor check` on the final next-steps file; a non-zero exit stops the claim with `E-ROUTE-FLOOR` before any comment is posted. PR #1199 (merged 2026-12-04) made the check part of enforcement. | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:115` `route-floor`; code: `src/superclaude/cli/issue_pipeline/cli.py:1109` `route-floor` |
+| CLM-12 | The watcher records the claim in its own state file: **claim store** | automatic | The decision cycle writes `dispatch.json`, never in a dry run. Live record, test issue 1230: the entry read state `claimed` with `launches` 1, and `launch_prompt` was null in the entry while the kept line in `launch-prompts.json` held the prompt. | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_watch/cycle.py:2203` `run_cycle`; live: `docs/designs/issue-watcher-live-test.md:158` `Claim` (Met, with findings) |
+
+Labels I am unsure of: none. CLM-03 is `automatic` because the code holds the value `True`; the requirements file lists `False` and the status-pipelines design cites an old line, both for the conflicts section.
+
+Handoff notes: the claim, its store entry and its handoff record are one handoff; its note is under Phase 4 beside the row that writes the handoff record.
 
 ## Phase 4: Handoff to the coordinator and adoption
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
