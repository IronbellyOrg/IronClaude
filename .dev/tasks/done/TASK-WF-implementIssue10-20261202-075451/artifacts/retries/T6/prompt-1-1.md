a4e9657fb37dae25b9ddaba68e7b3a061dfb3f6b
Review one task for spec compliance.

Task brief: Task 6 (T6): Add the stoprule round-trip fixture and test file

Depends on: Task 5

Create tests/review/test_review_stoprule_roundtrip.py and the fixture folder tests/review/fixtures/stoprule_roundtrip/. Fixture decision (RP-4 section 6.4): use tests/skills/fixtures/stoprule/ctl-r1/ (review3-claims.jsonl, review3-expected.json, spec-v2.md, spec-v3.md) read in place from the repository root, wrapped the way scaffold_review2_report does in tests/skills/test_stoprule_script.py (line 1901). All 8 claims there have prior null, so add scaffolded prior records (one resolved prior and one unresolved prior) as a JSON file in the new fixture folder whose name and test docstring say it is test scaffolding.

Load stoprule.py by path with importlib exactly as tests/skills/test_stoprule_script.py lines 20-24 do. Build a finalized review-3 report from the real fixture: drive stoprule's own commands the way that test file does (begin, seal, grade-prep and apply-grades with canned grader replies, finalize) where an existing helper makes that practical, otherwise write the records with stoprule's own pure functions (chained, final_records, verdict_record, render_tail). Either way the built report must pass stoprule.py check with exit 0, so the fixture is a real report and not a lookalike. Tests, each its own function:

- Round trip: from_stoprule maps the report; the result passes ledger.load after ledger.save, verdict and capture work, the digest equals the sha256 of the fence text, and the derivable counts match: the verdict record's confirmed count equals the number of open blocking rows that come from claims, prior rows excluded (M2), and the critical-plus-major count of rows that come from claims with no prior equals stoprule.label_counts m0_label_cm for this fixture (M2; no claim is dropped before the seal in it). Every mapped row's severity_max is MINOR, MAJOR or CRITICAL (a ledger._SEV_RANK lookup succeeds for every row). The outside-scope count stays in stoprule's count command and is not compared (RP-4 table 3 row 1).
- Status map: the scaffolded resolved prior becomes a resolved row, the unresolved prior becomes an open blocking row, and a minor claim becomes an open non-blocking row; assert the two prior rows separately from the claim rows (M2).
- Empty report: a finalized stoprule report with zero claims and zero frozen priors (begin, seal with no claims, a negative audit, finalize; it has a verdict record, PASS, no final records, and passes stoprule.py check with exit 0) maps to a review-ledger/1 ledger with zero rows, empty brief_ids, verdict PASS and the digest set; it is not refused as not finalized.
- One refusal test for each case from_stoprule refuses that ledger.py:150-157 does not cover (no fence, an unclosed fence, a non-JSON ledger line, no sentinel or wrong digest, unsealed, seal hash mismatch after editing a claim line, not finalized (no verdict record), an unconfirmed claim, a real unclaimed audit hunk, alone and together with a confirmed claim, modelled on tests/skills/test_stoprule_script.py::test_audit_real_true_on_an_unclaimed_hunk_is_a_confirmed_audit_defect, an uncovered-hunk record, alone and together with a confirmed claim (its own test, so the uncovered-hunk refusal cannot regress unseen), and a FAIL verdict with reason incomplete that holds neither an audit hunk nor an uncovered-hunk record), each asserting StopruleMapError and the case name in the message; for the seal-hash case also assert stoprule.py check exits 6 on the same edited file.
- Cap agreement: the default of stoprule's --cap argument (stoprule.py line 1940, read through build_parser), ledger.new_ledger's cap_reviews and stoprule.CAP_SENTENCE ("at most 2 fix cycles (3 reviews)") agree, and ledger._decision returns ESCALATE for a FAIL at review 3 and REVISE at review 2. Do not use or mention reflect's _REFLECT_MAX_REVIEWERS (panel.py line 73): it caps reviewers per round and is a different number.
- Continuing the imported ledger: merge_round on it for the next round is refused by the existing round-number check (pins the shortcut of Task 5).

Acceptance criteria:
- uv run pytest tests/review/test_review_stoprule_roundtrip.py -q passes, and the file holds the tests above by name in its docstring list.
- If the round-trip test cannot pass, the executor follows the stop rule in Constraints and does not weaken the test, reword issue 520 AC1b or decide card D1.
- Nothing under tests/skills/ or src/superclaude/skills/ is modified.
Global constraints: Code changes stay in src/superclaude/cli/review/ and tests/review/ (with the fixture folder tests/review/fixtures/). Allowed source files: ledger.py, findings.py, findings_v2.py, verify_cmd.py. Allowed test files: test_review_ledger.py, test_review_findings.py, test_review_findings_v2.py, test_review_verify_citations.py, the new test_review_stoprule_roundtrip.py, test_review_default_template.py, and test_review_panel.py and test_review_panel_live7.py only when Task 7 relaxes that file's wonsol assert. ledger_cmd.py changes only if the mapping needs a command, and this plan adds none. Reflect stays untouched (no change under src/superclaude/cli/reflect/ or src/superclaude/skills/sc-reflect-protocol/, none to tests/cli/reflect/test_verdict_mapping.py); edit src/superclaude/ and never the .claude/ copies. cluster.py and card_convert.py are not allowed files and import findings_v2._check_citation (card_convert.py also imports findings._ID and findings.flat); tests/review/test_review_cluster.py:794 pins what cluster.py imports: keep every one of those names importable and do not rename findings private helpers. The shared citation check stays advisory; do not add a hard-fail parameter. Stop rule: if the stoprule round-trip test cannot pass, do not reword issue 520's AC1b and do not decide a card. Diff budget under 800 changed lines. Post nothing on any issue; touch nothing on issues 550, 877, 733, 734 or 890; delete no worktree or branch.
Start sha: a4e9657fb37dae25b9ddaba68e7b3a061dfb3f6b
Diff against the start snapshot: (the patch file /tmp/reflect-1002/diff-T6-1.patch, produced by `git diff a4e9657fb37dae25b9ddaba68e7b3a061dfb3f6b -- src tests`; the repository at /home/coder/workspaces/worktrees/IronClaude/issue-1002 is the tree under review)
Codegraph context: index_state: fresh checked_at: 2026-12-02T13:10:00Z worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1002. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change adds only a test file and a fixture; no source symbol changed, so no dependent is affected.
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
