0950b6ab4eb5454cb8532aef63a29a4eeaa5c776
Review one task for spec compliance.

Task brief: Task 7 (T7): Relax the wonsol assert and run the whole-change check

Depends on: Task 6

Owner card D5-A (RP-4 plan section 6.5): wonsol stays the default and stays provisional; gates check only that the default pointer resolves. In tests/review/test_review_default_template.py change line 41, `assert pnl.load_panel()["template_id"] == name == "wonsol"`, to check only `== name` (the pointer resolves to a packaged template). Then read the three other asserts that name wonsol (tests/review/test_review_default_template.py line 74, tests/review/test_review_panel.py line 360, tests/review/test_review_panel_live7.py line 44, the last in test_default_is_wonsol_and_classic_and_live7_keep_their_size) and decide for each whether it still serves the owner's answer. Change one only when it pins the default's name and nothing else; leave the size and shape checks. Write the decision for each of the four lines (kept or relaxed, and why) into ./artifacts/wonsol-asserts.md for the pull request body. The default itself does not change.

Whole-change check owned by this task (run on a branch rebased onto a fresh origin/integration; if pull request 953 or 951 has merged, this is the run that counts):
- make sync-dev, make verify-sync, make lint, then uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q, then grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py.
- git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol prints nothing, and git diff origin/integration -- src/superclaude/cli/reflect/contract.py shows no change.
- git diff --name-only origin/integration lists only files in the allowed lists of Constraints plus the task package, and git diff --shortstat origin/integration reports the changed-line count to quote against the 800-line budget.

Acceptance criteria:
- tests/review/test_review_default_template.py line 41 no longer contains the literal "wonsol" on its assert, and ./artifacts/wonsol-asserts.md has one decision line for each of the four wonsol asserts.
- make sync-dev and make verify-sync report no drift, make lint is clean, the pytest command prints zero failures and zero errors against RP-1's baseline (1325 passed, 1 skipped on its commit; RP-4 saw 1326 passed on integration ef96fe409, plus the new tests), and the grep count prints at least 38.
- The reflect diffs above print nothing, and the changed-line count is reported in the pull request body with the departure from RP-4 direction in rule 3 and the decision for each wonsol assert.
Global constraints: Code changes stay in src/superclaude/cli/review/ and tests/review/ (with the fixture folder tests/review/fixtures/). Allowed source files: ledger.py, findings.py, findings_v2.py, verify_cmd.py. Allowed test files: test_review_ledger.py, test_review_findings.py, test_review_findings_v2.py, test_review_verify_citations.py, the new test_review_stoprule_roundtrip.py, test_review_default_template.py, and test_review_panel.py and test_review_panel_live7.py only when Task 7 relaxes that file's wonsol assert. ledger_cmd.py changes only if the mapping needs a command, and this plan adds none. Reflect stays untouched (no change under src/superclaude/cli/reflect/ or src/superclaude/skills/sc-reflect-protocol/, none to tests/cli/reflect/test_verdict_mapping.py); edit src/superclaude/ and never the .claude/ copies. cluster.py and card_convert.py are not allowed files and import findings_v2._check_citation (card_convert.py also imports findings._ID and findings.flat); tests/review/test_review_cluster.py:794 pins what cluster.py imports: keep every one of those names importable and do not rename findings private helpers. The shared citation check stays advisory; do not add a hard-fail parameter. Stop rule: if the stoprule round-trip test cannot pass, do not reword issue 520's AC1b and do not decide a card. Diff budget under 800 changed lines. Post nothing on any issue; touch nothing on issues 550, 877, 733, 734 or 890; delete no worktree or branch.
Start sha: 0950b6ab4eb5454cb8532aef63a29a4eeaa5c776
Diff against the start snapshot: (the patch file /tmp/reflect-1002/diff-T7-1.patch, produced by `git diff 0950b6ab4eb5454cb8532aef63a29a4eeaa5c776 -- src tests`; the repository at /home/coder/workspaces/worktrees/IronClaude/issue-1002 is the tree under review)
Codegraph context: index_state: fresh checked_at: 2026-12-02T13:10:00Z worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1002. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change edits one test assert and adds a decisions file; no source symbol changed, so no dependent is affected.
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
