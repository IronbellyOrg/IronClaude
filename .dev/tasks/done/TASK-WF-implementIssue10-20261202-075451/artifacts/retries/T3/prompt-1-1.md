26f43dcb24b47613e2ed500ae61b28205fd9bcee
Review one task for spec compliance.

Task brief: Task 3 (T3): Lift the citation check out of verify_cmd into findings.py. Depends on Task 1 (done). Move verify_cmd._check into src/superclaude/cli/review/findings.py as check_citation_file(citation, snapshot, root, cache), with the same flags and reasons (missing-file with not-in-snapshot, outside-root or not-readable; out-of-range; quote-not-found) and the whitespace normalisation of verify_cmd._norm (equal to findings.flat). Add check_finding_citations(finding, snapshot, root, cache), which returns one row (citation number counting from 1, the citation, flag, reason) for every citation of the finding that passes check_citation_shape and skips a malformed one while still counting it. Rewrite the loop in verify_cmd.command to call check_finding_citations, and delete verify_cmd._check and verify_cmd._norm. Keep _snapshot_paths in verify_cmd.py. The module docstring and the advisory behaviour of verify_cmd stay as they are, so there is one copy of the check and none left in verify_cmd.py.
AC (T3.AC1) tests/review/test_review_verify_citations.py passes unchanged, including the byte-identical second run, so the precheck.json output of verify-citations does not change on its fixtures.
AC (T3.AC2) A new paired test in tests/review/test_review_verify_citations.py (or test_review_findings.py) feeds check_finding_citations a findings-v1 finding built through findings.parse_block that cites a missing file, one citation past the end of its file and one with a quote that is absent, and gets the three flags; the same finding with a good citation gets none.
AC (T3.AC3) grep for the names _check and _norm in src/superclaude/cli/review/verify_cmd.py finds no definition.
Global constraints: Code changes stay in src/superclaude/cli/review/ and tests/review/ (with the fixture folder tests/review/fixtures/). Allowed source files: ledger.py, findings.py, findings_v2.py, verify_cmd.py. Allowed test files: test_review_ledger.py, test_review_findings.py, test_review_findings_v2.py, test_review_verify_citations.py, the new test_review_stoprule_roundtrip.py, test_review_default_template.py, and test_review_panel.py and test_review_panel_live7.py only when Task 7 relaxes that file's wonsol assert. ledger_cmd.py changes only if the mapping needs a command, and this plan adds none. Reflect stays untouched (no change under src/superclaude/cli/reflect/ or src/superclaude/skills/sc-reflect-protocol/, none to tests/cli/reflect/test_verdict_mapping.py); edit src/superclaude/ and never the .claude/ copies. cluster.py and card_convert.py are not allowed files and import findings_v2._check_citation (card_convert.py also imports findings._ID and findings.flat); tests/review/test_review_cluster.py:794 pins what cluster.py imports: keep every one of those names importable and do not rename findings private helpers. The shared citation check stays advisory; do not add a hard-fail parameter. Stop rule: if the stoprule round-trip test cannot pass, do not reword issue 520's AC1b and do not decide a card. Diff budget under 800 changed lines. Post nothing on any issue; touch nothing on issues 550, 877, 733, 734 or 890; delete no worktree or branch.
Start sha: 26f43dcb24b47613e2ed500ae61b28205fd9bcee
Diff against the start snapshot: (the patch file /tmp/reflect-1002/diff-T3-1.patch, produced by `git diff 26f43dcb24b47613e2ed500ae61b28205fd9bcee -- src tests`; the repository at /home/coder/workspaces/worktrees/IronClaude/issue-1002 is the tree under review)
Codegraph context: index_state: fresh checked_at: 2026-12-02T13:10:00Z worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1002. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: verify_cmd._check and _norm had no other caller in src or tests (Grep `verify_cmd\._`); the only caller was the loop in verify_cmd.command, now rewritten.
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
