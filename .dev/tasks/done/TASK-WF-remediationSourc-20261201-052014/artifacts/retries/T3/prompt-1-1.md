6cc2624c68d92bca2c55d8ee1b939d71fd01be13
Review one task for spec compliance.

Task brief: Task 3: Add a `run-rule` entry to RULE_PHRASES. Depends on: Task 2. Edit `tests/skills/test_worker_contract.py`. Add a `"run-rule"` key to the `RULE_PHRASES` dict (starts at line 25) as `(None, [<phrases>])`, with phrases copied word for word from the new subsection and each kept on one line there: one that carries "one Run per project", one that carries `run-current` and `run-list` with "before any", one that carries `run-create` with the person's instruction, one that carries `run-use` with "never makes a new Run", one that carries the owner's decision for a second Run, one that carries the rollover rule with "open workers", and one that carries "never runs `run-create` or `run-use`". No new test function is needed: `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` are parametrized over every key.
Acceptance criteria:
T3.AC1: `uv run pytest tests/skills/test_worker_contract.py -q` passes with the new key.
T3.AC2: `uv run pytest tests/skills/test_worker_contract.py -q -k run-rule` selects at least one passing positive case and one passing removal case.
T3.AC3: `make verify-sync` exits 0 after the edits (the source and its `.claude/` dev copies agree).
T3.AC4: Deleting one of the rule phrases from a temporary copy of the contract makes the removal case for `run-rule` fail as expected (covered by the existing parametrized test).

Global constraints:
- Change no other contract rule text; the new subsection is the only edit to `src/superclaude/core/WORKER-CONTRACT.md`.
- Edit only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and files under `.dev/issues/755/`; never stage or hand-edit anything under `.claude/`.
- No Orca call is made and no Run is created or switched by this plan; the `run-use` test and the owner decision on the three existing Runs stay pending.
- The contract text states only duties a coordinator can follow today. The stray-Run detector, the unread-question age check, a Run-aware `/sc:closeout` and a multi-Run observer are code changes outside this plan; they are recorded in Task 4 as not built and never described in the contract as existing.
- The debate behind the decision is in `.dev/issues/755/run-policy-debate/merged-recommendation.md`; Task 1 and Task 4 take their facts from it and keep its UNVERIFIED labels.

Start sha: 6cc2624c68d92bca2c55d8ee1b939d71fd01be13

Diff against the start snapshot: Run `git diff 6cc2624c68d92bca2c55d8ee1b939d71fd01be13 -- tests/skills/test_worker_contract.py` (one hunk of 13 added lines after the `brief-worktree-path-slot` entry of `RULE_PHRASES`, none removed). Codegraph context: index_state=fresh, checked_at=2026-12-01T06:26:37Z, worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-755, projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-755. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: `RULE_PHRASES` is read by `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed`, which are parametrized over its keys, and by `_check_rule`; no other dependents were found.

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
