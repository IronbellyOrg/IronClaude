8c0ee15f8e57a863f975c1940334e436130dc895
Review one task for spec compliance.

Task brief: ## Task 9: Record the decisions and run the local checks

Depends on: Task 8

Write ./artifacts/addendum-decisions.md with plain sections: each place checked (the S14 terminal-ask rule, standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] lines, HOW-WE-WORK line 382, the Never bullet grant-row parenthetical), what was changed and what was deliberately left, and how the S14 rule that only the person's own answer settles a terminal ask reads next to clause (c) (S14 concerns a terminal ask that the person answers; a relay does not change it, and "No order changes WC-3" stays true); record that the three-channel text rests on the owner's words quoted in the Constraints, relayed by the coordinator session and ordered for this session by the owner. Then run, in this order, and save each command's output and real exit status under ./artifacts/: make sync-dev; make verify-sync; uv run pytest on tests/skills/test_confirmation_channels.py, tests/skills/test_worker_contract.py, tests/skills/test_implement_severity_static.py and tests/skills/test_task_workspace_lifecycle.py; make lint; make verify-deps; make lint-architecture; make test. Write ./artifacts/local-checks.md in plain sections with one row per check (exact command, exit status, pass or failure, log line), the checks not run (shared install or update, live dashboard and Orca checks, release, tag and promotion, commit, push and PR) with the reason, and any failure with its cause and the evidence that separates it from this change. A failure is negative evidence, not a pass, and is never waived or skipped. Write ./artifacts/final-review-brief.md, the brief for the final independent review, naming merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 and the follow-up change (the working tree and index against that commit) together and saying the reviewers read both (write it before the staging step below, so the final-state check covers it). After the last edit of the task: stage the changed files and .dev/tasks explicitly with git add (never git add . and never generated .claude content), then record in ./artifacts/final-state.log the marker grep over the four WC-3 related files, git diff --quiet over them, the list of unmerged paths, the staged .claude check, and git status --porcelain -- .dev/tasks with no untracked or unstaged entry.

Acceptance criteria:
- T9.AC1: ./artifacts/addendum-decisions.md exists, names every place listed above with a changed or left-alone decision, and states how the S14 rule reads next to clause (c).
- T9.AC2: make sync-dev then make verify-sync, the four targeted test files, make lint, make verify-deps, make lint-architecture and make test each have a saved log and a real exit status in ./artifacts/; successes and any failure are listed separately in ./artifacts/local-checks.md, and no failure is inferred from silence.
- T9.AC3: ./artifacts/local-checks.md states that the shared install or update, live dashboard and Orca checks, release, tag and promotion, and commit, push and PR actions were not performed or are out of scope; ./artifacts/final-state.log shows an empty marker grep over src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/qa.md, plugins/superclaude/skills/sc-implement-protocol/refs/qa.md and src/superclaude/skills/sc-implement-protocol/refs/ledger.md, git diff --quiet exiting 0 over them, no unmerged paths, no staged .claude content, and no untracked or unstaged entry under .dev/tasks; no commit, push or PR action ran inside this task.
- T9.AC4: ./artifacts/final-review-brief.md exists and names commit 9f048cc63 and the follow-up diff (the working tree and index against that commit) together; the final review is run with that brief after Task 9 completes, and its verdict is recorded by the review itself on the ledger's FINAL line, not as a Task 9 artifact.
Global constraints: - Work only in this checkout on ironbelly/issue-1223, starting from merge commit 9f048cc634d9c09236cdf9d510f58f977831a366. Never amend, rebase or rewrite that commit. The executor does not commit; after the executor and the independent final review finish, the top-level job commits this change as one separate follow-up commit with the required Co-Authored-By line, pushes only this feature branch and uses /sc:pr-submit --monitor 3. The independent final review, by fresh read-only reviewers, covers merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 and this follow-up change together; the per-task reviews by fresh read-only reviewers are the executor's own, stated here once. The executor never pushes, merges, tags, releases, installs or updates a shared tool, calls Orca or binds a Run.
- Owner decision, relayed by the coordinator session COORD-IronClaude from the owner's words typed in the coordinator chat on 2026-12-08 at 00:38 UTC, and then ordered for this session by the owner in this session's own chat: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly".
- Canonical wording, used verbatim wherever a task says "the canonical clause": a confirmation counts only when it is one of three channels, naming the exact scope: (a) chat, the person's own chat message in the current conversation; (b) dashboard, a dashboard response (unchanged definition); (c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time. Only clause (b) waits for the release of the dashboard answer path; clauses (a) and (c) have no release gate. What never counts: another agent's message; a coordinator's own word, inference or summary; a relay that does not quote the person's words or is not specific to the exact scope; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create.
- Short form, used in the restatements: "a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope".
- Change only text that states the confirmation rule, and its pins in tests. Keep every other production safeguard and every integration rule. Not edited: the S14 terminal-ask rule, the standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] mechanism about worker asks, the Never bullet's grant-row parenthetical, imported historical .dev evidence and all code. The GitHub approval evidence of an issue plan stays as it is. Make no code change: reading a dashboard response or a relay in the plan-approval flow stays a stated code follow-up.
- Keep source and plugin mirror pairs byte-identical. Run make sync-dev, then make verify-sync. Stage .dev/tasks and the changed files explicitly; never stage generated .claude content and never run git add . Keep evidence under ./artifacts/.
Start sha: 8c0ee15f8e57a863f975c1940334e436130dc895
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/addendum-decisions.md b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/addendum-decisions.md
new file mode 100644
index 000000000..d6aac218f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/addendum-decisions.md
@@ -0,0 +1,40 @@
+# Addendum decisions: the three-channel confirmation rule
+
+## Basis
+
+The three-channel text rests on the owner's words quoted in the plan Constraints: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly". The coordinator session COORD-IronClaude relayed those words from the owner's chat on 2026-12-08 at 00:38 UTC, and the owner then ordered this refactor for this session in this session's own chat ("Yes, in this session: write an addendum plan, review it, and make a separate follow-up commit after the merge commit"). The follow-up is one separate commit after merge commit 9f048cc63, made by the top-level job.
+
+## Places checked (live text read before editing; hunks compared with merge commit 9f048cc63)
+
+| Place | Decision | What changed or why left alone |
+|---|---|---|
+| WC-3 definition block, `src/superclaude/core/WORKER-CONTRACT.md:60-65` | changed | Three channels (chat, dashboard, relay) in the canonical wording; owner quote kept and the 2026-12-08 extension added; Scope, What never counts, Timing, Recording and the executor-invented-approval bullet restated. |
+| Ruling-halt bullet, `WORKER-CONTRACT.md:59` | changed | A coordinator's own reply is "another agent's message" and not acceptance; the coordinator's relay under clause (c) is. A Ruling halt is still reported blocked and never asked; decision D2 wording kept. |
+| WC-17 line, `WORKER-CONTRACT.md:67` | changed | Source-of-approval sentence names the person's dashboard response or the coordinator's relay of the person's approval, each as WC-3 defines it; "the coordinator's own word is never the approval", the six own-ask steps, the O1 clause and the single "- **WC-17." line kept. |
+| Plan approval bullet, `WORKER-CONTRACT.md:453` | changed | Relay added to the approval sources; the code follow-up sentence now reads "Reading a dashboard response or a relay in this flow is a code follow-up" with the `approval_record` sentence; no code changed. |
+| Never bullet grant-row parenthetical, `WORKER-CONTRACT.md:471` | left alone | It already points at WC-3; byte-identical to the merge commit and still ends with the settlement-limit sentence. |
+| S14 terminal-ask rule, `WORKER-CONTRACT.md:174` (table row), `:328` | left alone | See the reading below. |
+| Standing orders O1 to O9, `WORKER-CONTRACT.md:314-328` | left alone | "No order changes WC-3" stays true. |
+| WC-13 (`:71`), WC-20 (`:73`) | left alone | They govern worker asks and worker messages, not confirmations. |
+| [ASK-RELAY] lines, `WORKER-CONTRACT.md:137-174` | left alone | They relay worker asks to the person: a different thing from a relay of a confirmation. |
+| `src/superclaude/skills/sc-implement-protocol/refs/qa.md` lines 217, 248, 254, 256, and its plugin mirror | changed | Three channels in the accepted-minor comparison cell, the Halt row ("coordinator's specific relay"), the Ruling paragraph (one line, commit-boundary clause and eligibility sentence kept) and the provenance sentence; mirror byte-identical. |
+| `SKILL.md` E-NO-RULING row (line 42) and its mirror | changed | Names the coordinator's specific relay; still points at the `refs/qa.md` Halt table. |
+| `refs/ledger.md` Ruling line text (line 68), a relay example and its mirror | changed | Three channels, relay provenance (the person's words as relayed and the relaying coordinator's name); one relay example Ruling line (line 208) matching the Ruling regex; chat and dashboard examples unchanged. |
+| `src/superclaude/core/HOW-WE-WORK.md:114` and the `sc-recommend` mirror | changed | E-HALT-QA step names the coordinator's relay that names the exact step; only line 114 changed (diff against the merge commit has one hunk per file). |
+| `HOW-WE-WORK.md:382` and the other "relay" mentions | left alone | They are about screens and asks, not confirmations. |
+| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 720, 725, 2207 | changed | Three channels stated; dashboard release timing kept; the stale citations now give the live WC-3 definition block `WORKER-CONTRACT.md:60-65`. |
+| `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:30` ("A person answers in chat, by a dashboard response or through the coordinator relay.") | left alone on purpose | It already lists the relay and is not a statement of the two-channel rule; no change needed. |
+| Tests | changed | `tests/skills/test_confirmation_channels.py` (three channels, relay requirements, no-release-gate pin, exempt clause (c) definition line in the relay scan, three new tests), `tests/skills/test_worker_contract.py` (WC-3, WC-17 and Plan approval pins), `tests/skills/test_task_workspace_lifecycle.py` (qa.md pins), `tests/skills/test_implement_severity_static.py` (one allow-list entry for the relay example line). |
+
+## How the S14 terminal-ask rule reads next to clause (c)
+
+S14 concerns a terminal ask (`DECISION NEEDED:` marker or selection) that the person answers in their own terminal: only a later human record in the worker's transcript settles it (`WORKER-CONTRACT.md:148`, `:150`, `:328`). A coordinator's relay does not change that: clause (c) governs who can confirm a Ruling, a grant row or a pass record, and an S14 ask is not settled by any coordinator message, relay included. "No order changes WC-3 and WC-13 ... the S14 rule that only the person's own answer settles a terminal ask" stays true, and the lines that say only the person's yes in chat starts `/sc:closeout` or allows archive and retire (`WORKER-CONTRACT.md:458`, `:463`) are unchanged. A coordinator that holds a relay of the person's own confirmation that quotes the person's words and names the exact scope may use it for a Ruling, grant row or pass record; it does not settle a pending terminal ask on the worker's side.
+
+## Review findings of the plan that were recorded, not repaired, and how execution handled them
+
+- M4 (the pin at `test_confirmation_channels.py` for "the person's dashboard response as WC-3 defines it"): replaced by the new WC-17 relay wording in `test_a_dashboard_response_counts_everywhere_the_person_confirms`.
+- M5 (capital "Reading"): the Plan approval bullet keeps two sentences and the pin uses "Reading a dashboard response or a relay in this flow is a code follow-up".
+- M6 (Scope bullet against S14): handled by the reading above; no carve-out sentence was added to WC-3 because the plan keeps S14 unchanged.
+- M7 (two recorders in the Ruling-halt bullet): wording kept as the plan states it; the agent in the session that holds the confirmation records it (WC-3 Recording), and the coordinator relays it to that agent.
+- M10 (guards against "peer", "WC-18", "WC-19" on the first WC-3 and WC-17 lines): the new wording avoids those words; the guard test passes.
+- M8 (final-state log ordering): `final-review-brief.md` and the other evidence are written before the staging step; the final-state log is the last file written and is staged afterwards without another write.
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-review-brief.md b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-review-brief.md
new file mode 100644
index 000000000..16969c9d8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-review-brief.md
@@ -0,0 +1,7 @@
+# Brief for the final independent review
+
+Reviewers: fresh read-only reviewers. Scope: merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 and the follow-up change together. The follow-up change is the working tree and index of `/home/coder/workspaces/worktrees/IronClaude/issue-1223` against that commit (`git diff 9f048cc63`; 14 files: the worker contract, the QA reference, the implement SKILL and ledger, the routing guide, the architecture reference, their plugin mirrors and four test files).
+
+Read both: the merge commit (`git show 9f048cc63`, including how it resolved `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, evidence in `.dev/tasks/done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/merge-decisions.md`) and the follow-up that changes the two-channel confirmation rule to three channels (chat message, dashboard response, coordinator's specific relay that quotes the person's words and names the exact scope).
+
+Check: the plan `.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/TASK-WF-ironclaudeAddend-20261208-015508.md` and its Constraints; that no two-channel statement of the rule remains; that unchanged rules (S14, standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] lines, the Never bullet) are byte-identical to the merge commit; that source and plugin mirrors are byte-identical; the logs in `.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/` and `local-checks.md` (one failed check, `make verify-deps`, with its cause).
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log
new file mode 100644
index 000000000..460e76b38
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log
@@ -0,0 +1,38 @@
+# final-state.log, written once after the last edit and staged immediately after; the log never records its own state, so every .dev/tasks check below excludes this file's path (.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log)
+$ grep -nE '^(<<<<<<<|=======|>>>>>>>)' src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+rc=1 (1 = no marker lines)
+$ git diff --quiet -- src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+rc=0 (0 = working copy equals index)
+$ git diff --cached --name-only | grep -v '^.dev/tasks/' (staged files outside .dev/tasks)
+docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+plugins/superclaude/skills/sc-implement-protocol/SKILL.md
+plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md
+plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
+plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+src/superclaude/core/HOW-WE-WORK.md
+src/superclaude/core/WORKER-CONTRACT.md
+src/superclaude/skills/sc-implement-protocol/SKILL.md
+src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+src/superclaude/skills/sc-implement-protocol/refs/qa.md
+tests/skills/test_confirmation_channels.py
+tests/skills/test_implement_severity_static.py
+tests/skills/test_task_workspace_lifecycle.py
+tests/skills/test_worker_contract.py
+rc=0
+$ git diff --name-only -- . ':(exclude).dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log' (unstaged tracked files, log excluded)
+rc=0 (output above empty = none; git diff itself exits 0)
+$ git ls-files -u (unmerged paths)
+rc=0 (output above empty = none)
+$ git diff --cached --name-only | grep '^.claude/'
+rc=1 (1 = none staged)
+$ mirrors
+equal skills/sc-implement-protocol/refs/qa.md
+equal skills/sc-implement-protocol/refs/ledger.md
+equal skills/sc-implement-protocol/SKILL.md
+equal HOW-WE-WORK.md
+$ git status --porcelain -- .dev/tasks ':(exclude).dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log' | grep -v '^A  ' (untracked or unstaged entries, log excluded)
+rc=1 (1 = no such entry)
+$ git status --porcelain -- .dev/tasks ':(exclude).dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log' | wc -l (staged entries counted)
+60
+$ git log -1 --format=%H (HEAD, merge commit unchanged)
+9f048cc634d9c09236cdf9d510f58f977831a366
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md
new file mode 100644
index 000000000..de2118c4b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md
@@ -0,0 +1,36 @@
+# Local checks (Task 9)
+
+All commands ran from the repo root `/home/coder/workspaces/worktrees/IronClaude/issue-1223` through `/tmp/ironclaude-t9-run.sh`, which saves the command, the output and the real exit status in `./artifacts/`. Earlier per-task logs: `t4-severity-static.log`, `t7-confirmation-channels.log`, `t8-targeted.log`, `t8-mutation-check.log`.
+
+## Passed
+
+| # | Command | Exit | Result | Log line |
+|---|---|---|---|---|
+| 1 | `make sync-dev` | 0 | pass | `./t9-1-sync-dev.log` last line `rc=0` |
+| 2 | `make verify-sync` | 0 | pass ("All components in sync.") | `./t9-2-verify-sync.log` |
+| 3 | `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py tests/skills/test_implement_severity_static.py tests/skills/test_task_workspace_lifecycle.py -q -p no:cacheprovider` | 0 | pass, 1345 passed | `./t9-3-targeted-pytest.log` ("1345 passed in 4.11s") |
+| 4 | `make lint` | 0 | pass ("All checks passed!"; includes lint-architecture) | `./t9-4-lint.log` |
+| 5 | `make lint-architecture` | 0 | pass (5 warnings, policy compliant) | `./t9-6-lint-architecture.log` |
+| 6 | `make test` | 0 | pass, 34587 passed, 70 skipped, 2 xfailed in 32m50s | `./t9-7-make-test.log` ("34587 passed, 70 skipped, 2 xfailed") |
+
+## Failed
+
+| # | Command | Exit | Result | Log line |
+|---|---|---|---|---|
+| 7 | `make verify-deps` | 2 | FAIL | `./t9-5-verify-deps.log`: "FAIL: new top-level dependencies detected outside AC3 allow-list: + py-cpuinfo2" |
+
+This failure is negative evidence. It is not waived, not skipped and not a pass.
+
+Cause: the checkout `.venv` now holds the dev dependencies. `make install` (the earlier release-sync job, with the coordinator's go, recorded in `../../../done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-make-install.log`) installed `pytest-benchmark`, which requires `py-cpuinfo2` (`uv.lock:1185`), while `scripts/dependency_baseline.txt:49` lists `py-cpuinfo`. The earlier run of the same check, before that install (27 packages installed), passed: `.dev/tasks/done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-make-verify-deps.log` ("PASS ... EXIT=0"); this run sees 39 installed packages.
+
+Evidence that separates it from this change: this change touches no dependency file (`git diff 9f048cc63 --name-only` lists none of `pyproject.toml`, `uv.lock`, `scripts/` or requirements files; `git status` shows none of them modified), and the check reads installed packages, not the edited Markdown or tests. The pull request's CI runs this check in a clean environment and is the authoritative run (coordinator instruction, 2026-12-08); the checkout `.venv` was not uninstalled and no dependency file was edited. Updating `scripts/dependency_baseline.txt` is outside this addendum's scope and was not done; it needs a separate decision.
+
+## Not run, with the reason
+
+| Check | Reason |
+|---|---|
+| shared install or `update.sh` | Not authorized; the plan forbids shared installs. |
+| live dashboard and Orca checks | Not applicable: no code changed, and the plan forbids Orca calls and Run binding. |
+| release, tag and promotion | Not authorized; no release is part of this change. |
+| commit, push and PR | Separate top-level operations after the final review; not performed by this task. |
+| `uv build` | Not in this plan's Task 9 list (the earlier merge job ran it). |
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-1-sync-dev.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-1-sync-dev.log
new file mode 100644
index 000000000..a3fc04696
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-1-sync-dev.log
@@ -0,0 +1,11 @@
+$ make sync-dev
+# started 2026-12-08T02:13:01Z
+🔄 Syncing src/superclaude/ → .claude/ for local development...
+✅ Sync complete.
+   Skills:    30 directories
+   Agents:    45 files
+   Commands:  38 files
+   Hooks:     20 files
+   Templates: 52 files
+# finished 2026-12-08T02:13:04Z
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-2-verify-sync.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-2-verify-sync.log
new file mode 100644
index 000000000..5e1b34272
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-2-verify-sync.log
@@ -0,0 +1,209 @@
+$ make verify-sync
+# started 2026-12-08T02:13:04Z
+🔍 Verifying src/superclaude/ ↔ .claude/ sync...
+
+=== Skills ===
+  ✅ ccsession-tag
+  ✅ confidence-check
+  ✅ sc-adversarial-protocol
+  ✅ sc-auggie-review-protocol
+  ✅ sc-bare-review
+  ✅ sc-brainstorm-protocol
+  ✅ sc-cleanup-audit-protocol
+  ✅ sc-cli-eval-protocol
+  ✅ sc-closeout-protocol
+  ✅ sc-coordinator-protocol
+  ✅ sc-crash-recovery
+  ✅ sc-git-protocol
+  ✅ sc-graph-protocol
+  ✅ sc-impact-protocol
+  ✅ sc-implement-protocol
+  ✅ sc-init-lite-protocol
+  ✅ sc-issue-protocol
+  ✅ sc-pm-protocol
+  ✅ sc-post-release-protocol
+  ✅ sc-pr-submit-protocol
+  ✅ sc-recommend
+  ✅ sc-reflect-protocol
+  ✅ sc-release-split-protocol
+  ✅ sc-spec-panel-stoprule-protocol
+  ✅ sc-swarm-wizard-protocol
+  ✅ sc-sweep-protocol
+  ✅ sc-task-protocol
+  ✅ sc-troubleshoot-protocol
+  ✅ sc-validate-tests-protocol
+  ✅ sc-workflow-protocol
+
+=== Agents ===
+  ✅ audit-analyzer.md
+  ✅ audit-comparator.md
+  ✅ audit-consolidator.md
+  ✅ audit-scanner.md
+  ✅ audit-validator.md
+  ✅ auggie-reviewer.md
+  ✅ backend-architect.md
+  ✅ confidence-calibrator.md
+  ✅ debate-orchestrator.md
+  ✅ deep-research-agent.md
+  ✅ deep-research.md
+  ✅ devops-architect.md
+  ✅ eval-docs-loader.md
+  ✅ eval-run-reporter.md
+  ✅ eval-suite-author.md
+  ✅ evidence-validator.md
+  ✅ finding-grader.md
+  ✅ implement-retry-adviser.md
+  ✅ issue-estimator.md
+  ✅ issue-judge-t1.md
+  ✅ issue-judge-t2.md
+  ✅ issue-judge-t3.md
+  ✅ issue-worker-t1.md
+  ✅ issue-worker-t2.md
+  ✅ issue-worker-t3.md
+  ✅ merge-executor.md
+  ✅ performance-engineer.md
+  ✅ pm-agent.md
+  ✅ python-expert.md
+  ✅ quality-engineer.md
+  ✅ refactoring-expert.md
+  ✅ reflect-reviewer.md
+  ✅ repo-index.md
+  ✅ requirements-analyst.md
+  ✅ reuse-auditor.md
+  ✅ rf-qa-qualitative.md
+  ✅ rf-qa.md
+  ✅ root-cause-analyst.md
+  ✅ security-engineer.md
+  ✅ self-review.md
+  ✅ socratic-mentor.md
+  ✅ system-architect.md
+  ✅ technical-writer.md
+  ✅ troubleshoot-analyst.md
+  ✅ workflow-reviser.md
+
+=== Commands ===
+  ✅ adversarial.md
+  ✅ agent.md
+  ✅ analyze.md
+  ✅ auggie-review.md
+  ✅ brainstorm.md
+  ✅ business-panel.md
+  ✅ cleanup-audit.md
+  ✅ cleanup.md
+  ✅ cli-eval.md
+  ✅ closeout.md
+  ✅ coordinator.md
+  ✅ design.md
+  ✅ document.md
+  ✅ explain.md
+  ✅ git.md
+  ✅ graph.md
+  ✅ help.md
+  ✅ impact.md
+  ✅ implement.md
+  ✅ init-lite.md
+  ✅ issue.md
+  ✅ pm.md
+  ✅ post-release.md
+  ✅ pr-submit.md
+  ✅ recommend.md
+  ✅ reflect.md
+  ✅ release-split.md
+  ✅ research.md
+  ✅ spec-panel-stoprule.md
+  ✅ spec-panel.md
+  ✅ swarm-wizard.md
+  ✅ sweep.md
+  ✅ task.md
+  ✅ test.md
+  ✅ troubleshoot.md
+  ✅ validate-tests.md
+  ✅ workflow.md
+  ✅ worktrees.md
+
+=== Hooks ===
+  ✅ auggie-flag-clear.sh
+  ✅ block-bare-python.sh
+  ✅ codegraph-session-start.sh
+  ✅ estimate-agent-guard.sh
+  ✅ freshness-file-changed.sh
+  ✅ freshness-post-read.sh
+  ✅ freshness-pre-edit.sh
+  ✅ freshness-session-start.sh
+  ✅ freshness-subagent-start.sh
+  ✅ freshness-subagent-stop.sh
+  ✅ freshness-user-prompt.sh
+  ✅ launch-job-identity.sh
+  ✅ launch-level-guard.sh
+  ✅ launch-level-pre-push.sh
+  ✅ reject-workspace-writes.sh
+  ✅ require-orca-worktree-agent.sh
+  ✅ run-ledger-record.sh
+  ✅ sc-recommend-phase0.sh
+  ✅ worker-stop-guard.sh
+  ✅ pragmatic-subagent.js
+
+=== Templates ===
+  ✅ workflow/05_prd_template.md
+  ✅ workflow/03_project_plan_template.md
+  ✅ workflow/03_component_authoring_template.md
+  ✅ workflow/00_mdtm_template_simple_task.md
+  ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
+  ✅ workflow/06_architecture_proposal_template.md
+  ✅ workflow/02_mdtm_template_complex_task.md
+  ✅ workflow/04_feature_brief_template.md
+  ✅ workflow/changelog_template.md
+  ✅ workflow/01_mdtm_template_generic_task.md
+  ✅ workflow/99_mdtm_template_generic_task_old.md
+  ✅ documents/prd_template.md
+  ✅ documents/operational_guide_template.md
+  ✅ documents/GFxAI_Master_Documentation_Template.md
+  ✅ documents/tdd_template.md
+  ✅ documents/agent_template_analysis.md
+  ✅ documents/supplemental-doc-creation-checklist.md
+  ✅ documents/agent_template_qa.md
+  ✅ documents/skill_template.md
+  ✅ documents/roadmap_template.md
+  ✅ documents/agent_template_worker.md
+  ✅ documents/release-spec-template.md
+  ✅ documents/supplemental_doc_template.md
+  ✅ documents/technical_reference_template.md
+  ✅ documents/readme_template.md
+  ✅ modularization-template-review/qa-fix-summary_template.md
+  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
+  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
+  ✅ modularization-template-review/research-notes_template.md
+  ✅ modularization-template-review/synthetic-dnsp-finding.contract
+  ✅ modularization-template-review/INDEX.md
+  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
+  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
+  ✅ modularization-template-review/track-scope-map_template.md
+  ✅ modularization-template-review/claim-evidence-matrix_template.md
+  ✅ modularization-template-review/qa-inventory_report_template.md
+  ✅ modularization-template-review/analyst-coverage-matrix_template.md
+  ✅ modularization-template-review/codebase-research_template.md
+  ✅ modularization-template-review/analyst-completeness_report_template.md
+  ✅ modularization-template-review/analyst-gap-analysis_template.md
+  ✅ modularization-template-review/qa-lens_report_template.md
+  ✅ modularization-template-review/qa-consolidated-findings_template.md
+  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
+  ✅ modularization-template-review/qa-research-gap_report_template.md
+  ✅ modularization-template-review/qa-research-evidence_report_template.md
+  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
+  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
+  ✅ modularization-template-review/analyst-cross-validation_report_template.md
+  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
+  ✅ modularization-template-review/pipeline-complete_report_template.md
+  ✅ modularization-template-review/qa-source-fidelity_template.md
+  ✅ modularization-template-review/qa-research-depth_report_template.md
+  ✅ modularization-template-review/web-research_template.md
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+# finished 2026-12-08T02:13:05Z
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-4-lint.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-4-lint.log
new file mode 100644
index 000000000..23464a792
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-4-lint.log
@@ -0,0 +1,164 @@
+$ make lint
+# started 2026-12-08T02:13:11Z
+🔍 Checking architecture policy compliance...
+
+=== Check 1/2: Bidirectional Command ↔ Skill Links ===
+  ✅ [Check 1]: adversarial → sc-adversarial-protocol
+  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
+  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
+  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
+  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
+  ✅ [Check 1]: closeout → sc-closeout-protocol
+  ✅ [Check 1]: coordinator → sc-coordinator-protocol
+  ✅ [Check 1]: git → sc-git-protocol
+  ✅ [Check 1]: graph → sc-graph-protocol
+  ✅ [Check 1]: impact → sc-impact-protocol
+  ✅ [Check 1]: implement → sc-implement-protocol
+  ✅ [Check 1]: init-lite → sc-init-lite-protocol
+  ✅ [Check 1]: issue → sc-issue-protocol
+  ✅ [Check 1]: pm → sc-pm-protocol
+  ✅ [Check 1]: post-release → sc-post-release-protocol
+  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
+  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
+  ✅ [Check 1]: reflect → sc-reflect-protocol
+  ✅ [Check 1]: release-split → sc-release-split-protocol
+  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
+  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
+  ✅ [Check 1]: sweep → sc-sweep-protocol
+  ✅ [Check 1]: task → sc-task-protocol
+  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
+  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
+  ✅ [Check 1]: workflow → sc-workflow-protocol
+  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
+  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
+  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
+  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
+  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
+  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
+  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
+  ✅ [Check 2]: sc-git-protocol ← git.md
+  ✅ [Check 2]: sc-graph-protocol ← graph.md
+  ✅ [Check 2]: sc-impact-protocol ← impact.md
+  ✅ [Check 2]: sc-implement-protocol ← implement.md
+  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
+  ✅ [Check 2]: sc-issue-protocol ← issue.md
+  ✅ [Check 2]: sc-pm-protocol ← pm.md
+  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
+  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
+  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
+  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
+  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
+  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
+  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
+  ✅ [Check 2]: sc-task-protocol ← task.md
+  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
+  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
+  ✅ [Check 2]: sc-workflow-protocol ← workflow.md
+
+=== Check 3/4: Command Size Limits ===
+  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (481 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)
+
+=== Check 6: Activation Section Present (for paired commands) ===
+  ✅ [Check 6]: adversarial.md has ## Activation
+  ✅ [Check 6]: auggie-review.md has ## Activation
+  ✅ [Check 6]: brainstorm.md has ## Activation
+  ✅ [Check 6]: cleanup-audit.md has ## Activation
+  ✅ [Check 6]: cli-eval.md has ## Activation
+  ✅ [Check 6]: closeout.md has ## Activation
+  ✅ [Check 6]: coordinator.md has ## Activation
+  ✅ [Check 6]: git.md has ## Activation
+  ✅ [Check 6]: graph.md has ## Activation
+  ✅ [Check 6]: impact.md has ## Activation
+  ✅ [Check 6]: implement.md has ## Activation
+  ✅ [Check 6]: init-lite.md has ## Activation
+  ✅ [Check 6]: issue.md has ## Activation
+  ✅ [Check 6]: pm.md has ## Activation
+  ✅ [Check 6]: post-release.md has ## Activation
+  ✅ [Check 6]: pr-submit.md has ## Activation
+  ✅ [Check 6]: reflect.md has ## Activation
+  ✅ [Check 6]: release-split.md has ## Activation
+  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
+  ✅ [Check 6]: swarm-wizard.md has ## Activation
+  ✅ [Check 6]: sweep.md has ## Activation
+  ✅ [Check 6]: task.md has ## Activation
+  ✅ [Check 6]: troubleshoot.md has ## Activation
+  ✅ [Check 6]: validate-tests.md has ## Activation
+  ✅ [Check 6]: workflow.md has ## Activation
+
+=== Check 8: Skill Frontmatter Completeness ===
+  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
+  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
+  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
+  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
+  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
+  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
+  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
+  ✅ [Check 8]: sc-git-protocol frontmatter complete
+  ✅ [Check 8]: sc-graph-protocol frontmatter complete
+  ✅ [Check 8]: sc-impact-protocol frontmatter complete
+  ✅ [Check 8]: sc-implement-protocol frontmatter complete
+  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
+  ✅ [Check 8]: sc-issue-protocol frontmatter complete
+  ✅ [Check 8]: sc-pm-protocol frontmatter complete
+  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
+  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
+  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
+  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
+  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
+  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
+  ✅ [Check 8]: sc-task-protocol frontmatter complete
+  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
+  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
+  ✅ [Check 8]: sc-workflow-protocol frontmatter complete
+
+=== Check 9: Protocol Naming Consistency ===
+  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
+  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
+  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
+  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
+  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
+  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
+  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
+  ✅ [Check 9]: sc:git-protocol ends in -protocol
+  ✅ [Check 9]: sc:graph-protocol ends in -protocol
+  ✅ [Check 9]: sc:impact-protocol ends in -protocol
+  ✅ [Check 9]: sc:implement-protocol ends in -protocol
+  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
+  ✅ [Check 9]: sc:issue-protocol ends in -protocol
+  ✅ [Check 9]: sc:pm-protocol ends in -protocol
+  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
+  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
+  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
+  ✅ [Check 9]: sc-spec-panel-stoprule-protocol ends in -protocol
+  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
+  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
+  ✅ [Check 9]: sc:task-protocol ends in -protocol
+  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
+  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
+  ✅ [Check 9]: sc:workflow-protocol ends in -protocol
+
+=== Check 10: Workspace Suffix Blocklist ===
+  ✅ [Check 10]: no *-workspace directories under .claude/skills/
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+# finished 2026-12-08T02:13:14Z
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-5-verify-deps.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-5-verify-deps.log
new file mode 100644
index 000000000..ccc889aa1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-5-verify-deps.log
@@ -0,0 +1,25 @@
+$ make verify-deps
+# started 2026-12-08T02:13:14Z
+🔍 Verifying Python dependency allow-list (AC3 / R-015)...
+Baseline allow-list size: 47
+Currently installed:      39
+Allow-listed but not installed (informational, not a failure):
+  - black
+  - build
+  - exceptiongroup
+  - platformdirs
+  - py-cpuinfo
+  - pyproject-hooks
+  - pytokens
+  - sniffio
+  - tomli
+
+FAIL: new top-level dependencies detected outside AC3 allow-list:
+  + py-cpuinfo2
+
+AC3 (R-015) permits only `pexpect` and `jsonschema` as additions.
+If this addition is intentional and approved, update:
+  scripts/dependency_baseline.txt
+make: *** [Makefile:358: verify-deps] Error 1
+# finished 2026-12-08T02:13:14Z
+rc=2
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-6-lint-architecture.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-6-lint-architecture.log
new file mode 100644
index 000000000..37dc0593a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/t9-6-lint-architecture.log
@@ -0,0 +1,161 @@
+$ make lint-architecture
+# started 2026-12-08T02:13:14Z
+🔍 Checking architecture policy compliance...
+
+=== Check 1/2: Bidirectional Command ↔ Skill Links ===
+  ✅ [Check 1]: adversarial → sc-adversarial-protocol
+  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
+  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
+  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
+  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
+  ✅ [Check 1]: closeout → sc-closeout-protocol
+  ✅ [Check 1]: coordinator → sc-coordinator-protocol
+  ✅ [Check 1]: git → sc-git-protocol
+  ✅ [Check 1]: graph → sc-graph-protocol
+  ✅ [Check 1]: impact → sc-impact-protocol
+  ✅ [Check 1]: implement → sc-implement-protocol
+  ✅ [Check 1]: init-lite → sc-init-lite-protocol
+  ✅ [Check 1]: issue → sc-issue-protocol
+  ✅ [Check 1]: pm → sc-pm-protocol
+  ✅ [Check 1]: post-release → sc-post-release-protocol
+  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
+  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
+  ✅ [Check 1]: reflect → sc-reflect-protocol
+  ✅ [Check 1]: release-split → sc-release-split-protocol
+  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
+  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
+  ✅ [Check 1]: sweep → sc-sweep-protocol
+  ✅ [Check 1]: task → sc-task-protocol
+  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
+  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
+  ✅ [Check 1]: workflow → sc-workflow-protocol
+  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
+  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
+  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
+  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
+  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
+  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
+  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
+  ✅ [Check 2]: sc-git-protocol ← git.md
+  ✅ [Check 2]: sc-graph-protocol ← graph.md
+  ✅ [Check 2]: sc-impact-protocol ← impact.md
+  ✅ [Check 2]: sc-implement-protocol ← implement.md
+  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
+  ✅ [Check 2]: sc-issue-protocol ← issue.md
+  ✅ [Check 2]: sc-pm-protocol ← pm.md
+  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
+  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
+  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
+  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
+  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
+  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
+  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
+  ✅ [Check 2]: sc-task-protocol ← task.md
+  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
+  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
+  ✅ [Check 2]: sc-workflow-protocol ← workflow.md
+
+=== Check 3/4: Command Size Limits ===
+  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (481 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)
+
+=== Check 6: Activation Section Present (for paired commands) ===
+  ✅ [Check 6]: adversarial.md has ## Activation
+  ✅ [Check 6]: auggie-review.md has ## Activation
+  ✅ [Check 6]: brainstorm.md has ## Activation
+  ✅ [Check 6]: cleanup-audit.md has ## Activation
+  ✅ [Check 6]: cli-eval.md has ## Activation
+  ✅ [Check 6]: closeout.md has ## Activation
+  ✅ [Check 6]: coordinator.md has ## Activation
+  ✅ [Check 6]: git.md has ## Activation
+  ✅ [Check 6]: graph.md has ## Activation
+  ✅ [Check 6]: impact.md has ## Activation
+  ✅ [Check 6]: implement.md has ## Activation
+  ✅ [Check 6]: init-lite.md has ## Activation
+  ✅ [Check 6]: issue.md has ## Activation
+  ✅ [Check 6]: pm.md has ## Activation
+  ✅ [Check 6]: post-release.md has ## Activation
+  ✅ [Check 6]: pr-submit.md has ## Activation
+  ✅ [Check 6]: reflect.md has ## Activation
+  ✅ [Check 6]: release-split.md has ## Activation
+  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
+  ✅ [Check 6]: swarm-wizard.md has ## Activation
+  ✅ [Check 6]: sweep.md has ## Activation
+  ✅ [Check 6]: task.md has ## Activation
+  ✅ [Check 6]: troubleshoot.md has ## Activation
+  ✅ [Check 6]: validate-tests.md has ## Activation
+  ✅ [Check 6]: workflow.md has ## Activation
+
+=== Check 8: Skill Frontmatter Completeness ===
+  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
+  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
+  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
+  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
+  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
+  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
+  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
+  ✅ [Check 8]: sc-git-protocol frontmatter complete
+  ✅ [Check 8]: sc-graph-protocol frontmatter complete
+  ✅ [Check 8]: sc-impact-protocol frontmatter complete
+  ✅ [Check 8]: sc-implement-protocol frontmatter complete
+  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
+  ✅ [Check 8]: sc-issue-protocol frontmatter complete
+  ✅ [Check 8]: sc-pm-protocol frontmatter complete
+  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
+  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
+  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
+  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
+  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
+  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
+  ✅ [Check 8]: sc-task-protocol frontmatter complete
+  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
+  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
+  ✅ [Check 8]: sc-workflow-protocol frontmatter complete
+
+=== Check 9: Protocol Naming Consistency ===
+  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
+  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
+  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
+  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
+  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
+  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
+  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
+  ✅ [Check 9]: sc:git-protocol ends in -protocol
+  ✅ [Check 9]: sc:graph-protocol ends in -protocol
+  ✅ [Check 9]: sc:impact-protocol ends in -protocol
+  ✅ [Check 9]: sc:implement-protocol ends in -protocol
+  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
+  ✅ [Check 9]: sc:issue-protocol ends in -protocol
+  ✅ [Check 9]: sc:pm-protocol ends in -protocol
+  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
+  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
+  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
+  ✅ [Check 9]: sc-spec-panel-stoprule-protocol ends in -protocol
+  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
+  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
+  ✅ [Check 9]: sc:task-protocol ends in -protocol
+  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
+  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
+  ✅ [Check 9]: sc:workflow-protocol ends in -protocol
+
+=== Check 10: Workspace Suffix Blocklist ===
+  ✅ [Check 10]: no *-workspace directories under .claude/skills/
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+# finished 2026-12-08T02:13:16Z
+rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-08T01:58:55Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1223
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1223
call codegraph only when index_state: fresh, never to widen scope
Q2b: Markdown and logs only, no symbol dependents.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log
index 54c07d06b..460e76b38 100644
--- a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log
@@ -1,9 +1,9 @@
-# final-state.log, written after the last edit and after staging
-$ grep -nE '^(<<<<<<<|=======|>>>>>>>)' <4 files>
-marker_grep_rc=1 (1 = no marker lines)
-$ git diff --quiet -- <4 files>
-git_diff_quiet_rc=0
-$ git diff --cached --name-only (staged files)
+# final-state.log, written once after the last edit and staged immediately after; the log never records its own state, so every .dev/tasks check below excludes this file's path (.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log)
+$ grep -nE '^(<<<<<<<|=======|>>>>>>>)' src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+rc=1 (1 = no marker lines)
+$ git diff --quiet -- src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+rc=0 (0 = working copy equals index)
+$ git diff --cached --name-only | grep -v '^.dev/tasks/' (staged files outside .dev/tasks)
 docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
 plugins/superclaude/skills/sc-implement-protocol/SKILL.md
 plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md
@@ -18,18 +18,21 @@ tests/skills/test_confirmation_channels.py
 tests/skills/test_implement_severity_static.py
 tests/skills/test_task_workspace_lifecycle.py
 tests/skills/test_worker_contract.py
-$ git diff --name-only (unstaged tracked files)
-(end of unstaged list)
+rc=0
+$ git diff --name-only -- . ':(exclude).dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log' (unstaged tracked files, log excluded)
+rc=0 (output above empty = none; git diff itself exits 0)
 $ git ls-files -u (unmerged paths)
-(end of unmerged list)
+rc=0 (output above empty = none)
 $ git diff --cached --name-only | grep '^.claude/'
-staged_claude_rc=1 (1 = none)
+rc=1 (1 = none staged)
 $ mirrors
 equal skills/sc-implement-protocol/refs/qa.md
 equal skills/sc-implement-protocol/refs/ledger.md
 equal skills/sc-implement-protocol/SKILL.md
 equal HOW-WE-WORK.md
-$ git status --porcelain -- .dev/tasks (this log excluded: it is created by this command and staged right after)
-(end: lines above would be untracked or unstaged entries; none expected)
+$ git status --porcelain -- .dev/tasks ':(exclude).dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log' | grep -v '^A  ' (untracked or unstaged entries, log excluded)
+rc=1 (1 = no such entry)
+$ git status --porcelain -- .dev/tasks ':(exclude).dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log' | wc -l (staged entries counted)
+60
 $ git log -1 --format=%H (HEAD, merge commit unchanged)
 9f048cc634d9c09236cdf9d510f58f977831a366
diff --git a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md
index f942e12af..de2118c4b 100644
--- a/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md
+++ b/.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md
@@ -23,7 +23,7 @@ This failure is negative evidence. It is not waived, not skipped and not a pass.
 
 Cause: the checkout `.venv` now holds the dev dependencies. `make install` (the earlier release-sync job, with the coordinator's go, recorded in `../../../done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-make-install.log`) installed `pytest-benchmark`, which requires `py-cpuinfo2` (`uv.lock:1185`), while `scripts/dependency_baseline.txt:49` lists `py-cpuinfo`. The earlier run of the same check, before that install (27 packages installed), passed: `.dev/tasks/done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-make-verify-deps.log` ("PASS ... EXIT=0"); this run sees 39 installed packages.
 
-Evidence that separates it from this change: this change touches no dependency file (`git diff 9f048cc63 --name-only` lists none of `pyproject.toml`, `uv.lock`, `scripts/` or requirements files; `git status` shows none of them modified), and the check reads installed packages, not the edited Markdown or tests. Updating `scripts/dependency_baseline.txt` is outside this addendum's scope and was not done; it needs a separate decision.
+Evidence that separates it from this change: this change touches no dependency file (`git diff 9f048cc63 --name-only` lists none of `pyproject.toml`, `uv.lock`, `scripts/` or requirements files; `git status` shows none of them modified), and the check reads installed packages, not the edited Markdown or tests. The pull request's CI runs this check in a clean environment and is the authoritative run (coordinator instruction, 2026-12-08); the checkout `.venv` was not uninstalled and no dependency file was edited. Updating `scripts/dependency_baseline.txt` is outside this addendum's scope and was not done; it needs a separate decision.
 
 ## Not run, with the reason
 

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T9.AC3 at=.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log:22 anchor="no untracked or unstaged entry under .dev/tasks" chk=y,y,n,n family=evidence-not-recorded: final-state.log listed itself as an unstaged tracked file (line 22) while its status block said non-A-lines=0, and recorded no exit status for git status.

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
