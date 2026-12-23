8dd9a499a94e4be5bace7e19cf729dc26de7c31c
Review one task for spec compliance.

Task brief: ## Task 14: Add the pointer sentence to the three copies of the coordinator-handoff paragraph and sync

Depends on: Task 13

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (paragraph at line 150), `src/superclaude/skills/sc-issue-protocol/SKILL.md` (line 161) and `src/superclaude/commands/issue.md` (line 100). The three copies of the paragraph that starts `Coordinator handoff for `--pipeline none`` are identical today and must stay identical: append the same one sentence at the end of each, after the pinned sentence in `claim.md` (kept as is, `tests/skills/test_issue_protocol.py` near line 1477): a later claim of the same issue and stage, after the earlier round is settled, writes new claim files (level `none`) or a new handoff record, and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`. Add a pin test first in `tests/skills/test_issue_protocol.py` (the test `test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files` near lines 1462 to 1464 must stay green). Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The new sentence appears once in each of the three files, in the same words.
- `tests/skills/test_issue_protocol.py` has a pin for the sentence and `uv run pytest tests/issue_pipeline tests/skills -q` (whole folders, no filter) passes, including the exact-copy test, and its output is saved as `./artifacts/t14-full-green.log` (V1-2).
- `make verify-sync` exits 0 and `make lint` reports no new error.
- `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no new hit inside the edited paragraphs or the contract.
- Red and green logs `./artifacts/t14-red.log` and `./artifacts/t14-green.log` exist.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/SKILL.md:110

Acceptance criterion ids (in source order):
T14.AC1: The new sentence appears once in each of the three files, in the same words.
T14.AC2: `tests/skills/test_issue_protocol.py` has a pin for the sentence and `uv run pytest tests/issue_pipeline tests/skills -q` (whole folders, no filter) passes, including the exact-copy test, and its output is saved as `./artifacts/t14-full-green.log` (V1-2).
T14.AC3: `make verify-sync` exits 0 and `make lint` reports no new error.
T14.AC4: `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no new hit inside the edited paragraphs or the contract.
T14.AC5: Red and green logs `./artifacts/t14-red.log` and `./artifacts/t14-green.log` exist.
T14.AC6: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/SKILL.md:110
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: 8dd9a499a94e4be5bace7e19cf729dc26de7c31c
Diff against the start snapshot: diff --git a/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 800b8b334..123af4987 100644
--- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -97,7 +97,7 @@ Every file starts from a template of the skill and stays under `.dev/issues/`:
 
 After a claim, the agent the coordinator starts works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With `--pipeline none` no worktree is created and no agent is launched: open `.dev/issues/<N>/next-steps.md` in this checkout and run its commands in your own session.
 
-Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to resolve. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`. A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`) or a new handoff record (the other levels), and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`.
 
 ## Boundaries
 
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 6139a7225..3e8956920 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -158,7 +158,7 @@ For `--pipeline none` no worktree is created: `worktree_status` is `not_requeste
 
 `pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. A `handoff_status` of `already` or `blocked` keeps the level of the stored handoff: read it with `superclaude issue-pipeline handoff-show <D> --issue <N>`, because the stored level wins over the level picked in Wave 5.
 
-Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to resolve. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`. A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`) or a new handoff record (the other levels), and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`.
 
 Create mode adds these seven fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):
 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index feebb0428..63e57c072 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -147,7 +147,7 @@ The tasklist of issue `<N>` is the one package in the `to-do` folder of `.dev/ta
 3. A post or edit that fails -> STOP `E-POST-FAILED`; the files stay in `<D>`, and a re-run edits rather than duplicates because of the markers.
 4. After both comments are posted, run Wave 7, then Wave 8, unless the claim is at level none (`--pipeline none`, or `--prepare` with no `--pipeline`): then the claim ends here, with no Wave 7 and no Wave 8 (no worktree is created, no agent is launched, no `<D>/worktree.json` is written). A STOP anywhere in Waves 0 to 6, including `E-POST-FAILED`, means no Orca call after the Wave 0 check. Do not stage or commit `.dev/issues/` (default D24).
 
-Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to resolve. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`. A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`) or a new handoff record (the other levels), and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`.
 
 Coordinator handoff for `worktree` and `full`: from issue 949 the coordinator acts on these levels too, not only on `--pipeline none`. The claim starts no agent for them. It writes one durable handoff record (Wave 8) and ends. The project's primary coordinator then reads the record with `superclaude issue-pipeline handoff-show`, checks the three input files against their stored hashes, reserves the one start with `handoff-mark --to start-reserved`, runs `adopt-create`, `pending` and `brief.build`, and starts the only work agent in the issue worktree with `worker-start`, so every governed claim has exactly one Task and one Dispatch id. It reads the Run id and the Dispatch id from Orca (`worker-list`), never from a file the claim wrote. Level `full` with `--submit` (`full-submit`) is recorded and started the same way (contract amendment A5 was approved on 2026-12-03, issue 771).
 
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index f659bb158..31f1a904a 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -1484,6 +1484,25 @@ def test_the_coordinator_handoff_paragraph_states(needle):
     assert needle in _handoff_paragraph(COMMANDS / "issue.md")
 
 
+HANDOFF_ROUND_SENTENCE = (
+    "A later claim of the same issue and stage, after the earlier round is `settled`, "
+    "writes new claim files (level `none`) or a new handoff record (the other levels), "
+    "and the coordinator's `adopt-create` opens the next round; "
+    "the claim itself runs no `adopt-create`."
+)
+
+
+@pytest.mark.parametrize("path", HANDOFF_FILES, ids=lambda p: p.name)
+def test_the_handoff_paragraph_ends_with_the_next_round_sentence_once(path):
+    paragraph = _handoff_paragraph(path)
+    assert paragraph.count(HANDOFF_ROUND_SENTENCE) == 1
+    assert paragraph.rstrip().endswith(HANDOFF_ROUND_SENTENCE)
+    # it follows the pinned sentence about the empty worktree, it does not replace it
+    assert paragraph.index("settles the row as `started`") < paragraph.index(
+        HANDOFF_ROUND_SENTENCE
+    )
+
+
 def test_the_claim_still_writes_no_worktree_record_for_pipeline_none():
     assert "no `<D>/worktree.json` is written" in _text(REFS / "claim.md")
 

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits the coordinator-handoff paragraph (starts "Coordinator handoff for `--pipeline none`") in src/superclaude/skills/sc-issue-protocol/refs/claim.md, src/superclaude/skills/sc-issue-protocol/SKILL.md and src/superclaude/commands/issue.md, and adds pins to tests/skills/test_issue_protocol.py (HANDOFF_ROUND_SENTENCE and test_the_handoff_paragraph_ends_with_the_next_round_sentence_once, one case per file). The paragraph's readers: the exact-copy test test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files and the needle test test_the_coordinator_handoff_paragraph_states in tests/skills/test_issue_protocol.py (both green; the pinned sentence "a worker in that worktree settles the row as `started` with its Dispatch id" is untouched); the installed dot-claude copies were refreshed by make sync-dev and make verify-sync exits 0 (those copies are not staged). Evidence logs in the package artifacts folder: t14-red.log (3 failed before the edit), t14-green.log (tests/skills/test_issue_protocol.py: 413 passed), t14-full-green.log (tests/issue_pipeline and tests/skills whole, no filter: 11516 passed, 18 skipped, 2 xfailed). make lint exits 0 (5 existing architecture warnings, ruff clean).
Also changed beyond the plan's literal words: in the same paragraph, "the row stays for a person to settle" became "the row stays for a person to resolve" in all three copies (review item V1-7, so that the word settled has one meaning); no test pins the old word. The new sentence names "(the other levels)" for the handoff-record case so that it matches the Handoff duty in the contract.
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t14-red.log and t14-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
