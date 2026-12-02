2380066cb278828a75ce1b737ef42394ec1cefed
Review one task for spec compliance.

Task brief: Task 5 (T5): Add the digest field, the status map and the stoprule mapping to ledger.py

Depends on: Task 2

Edit src/superclaude/cli/review/ledger.py (the only source file; no CLI command). Additive only: a ledger without the new field must still load, and `load`, `new_ledger` and every existing function keep their behaviour. Add:

- An optional top-level field digest on a ledger: {"source": "stoprule-ledger", "sha256": <sha256 of the report's stoprule-ledger fence text, non-blank lines joined with newlines>}. Document it in the module docstring.
- class StopruleMapError(LedgerError), the named refusal.
- STOPRULE_STATUS_MAP from the final status of a stoprule claim (stoprule.py claim_statuses lines 913-949 and frozen_priors lines 902-910) to a ledger status: confirmed, confirmed-audit and unresolved-prior map to open with blocking true; minor, minor-form and late-found map to open with blocking false (stoprule lists them and never loops on them); resolved maps to resolved. unconfirmed and pending have no ledger status: they are refused.
- from_stoprule(report_text) returning a review-ledger/1 dict built from a finalized stoprule report. Read stoprule.py before writing it: load_ledger (150-167), reviewer_lines and reviewer_hash (202-207), final_records (1290-1333), verdict_record (1336-1348), render_tail's sentinel (1537-1543) and cmd_check (1600-1726). Do not import stoprule.py (it is a skill script, not package code); parse its fence and JSON lines directly. The result: doc from begin.spec_path, cap_reviews from begin.cap, one round entry n = begin.review with doc_sha256 = begin.spec_sha, the verdict and decision (decision through the existing _decision function), brief_ids = the blocking open row ids, and one row per final record (lid L1 upward, fp from the final record's qh, anchor from its quote, claim from its outcome, severity_max from the claim's claimed label upper-cased (stoprule writes lowercase labels such as major, and ledger.py:20 ranks only MINOR, MAJOR and CRITICAL, so a lowercase value would raise KeyError later) with MAJOR for a frozen prior or any label outside those three, category other, members naming reviewer stoprule, history with the stoprule trail). Set digest on the result.
- Refusals, each with a distinct message that begins with the case name: no stoprule-ledger fence or an unclosed one or a non-JSON line; no sentinel line, or its ledger= value differs from the first 12 hex characters of the digest; no seal record or a seal sha256 that differs from the recomputed reviewer hash; no verdict record (not finalized; key this refusal on the verdict record, never on the final records, because stoprule.final_records legitimately returns an empty list for a report with no claims and no frozen priors, and such a clean PASS report must map to a ledger with zero rows and brief_ids empty); a claim whose status has no ledger status (unconfirmed or pending); a report that holds a real audit hunk (stoprule.audit_hunks_real) or an uncovered-hunk record, or whose verdict reason is incomplete, whether or not it also holds a confirmed claim, because stoprule.py compute_verdict (lines 1162-1205) counts them as defects while final_records (lines 1290-1333) emits no row for them, so mapping would silently drop them. Mirror stoprule's own check only where the logic is exact and short; where it is not, refuse on the case and leave the full tamper check to stoprule.py check.
- shortcut: the imported ledger is a record with one round numbered by the stoprule review, so merge_round on it refuses the next round by its existing round-number check; upgrade when a stoprule loop needs to continue on the shared stack (issue 1004 or 1043).

AC (T5.AC1) tests/review/test_review_ledger.py gains a test that a ledger JSON written without the digest field still loads and merges a round, and a test that save and load keep a digest.
AC (T5.AC2) ledger.verdict, capture and render_merged_report work on a ledger returned by from_stoprule (checked in Task 6's tests).
AC (T5.AC3) Existing ledger tests and tests/review/test_review_cli.py pass unchanged.
Global constraints: Code changes stay in src/superclaude/cli/review/ and tests/review/ (with the fixture folder tests/review/fixtures/). Allowed source files: ledger.py, findings.py, findings_v2.py, verify_cmd.py. Allowed test files: test_review_ledger.py, test_review_findings.py, test_review_findings_v2.py, test_review_verify_citations.py, the new test_review_stoprule_roundtrip.py, test_review_default_template.py, and test_review_panel.py and test_review_panel_live7.py only when Task 7 relaxes that file's wonsol assert. ledger_cmd.py changes only if the mapping needs a command, and this plan adds none. Reflect stays untouched (no change under src/superclaude/cli/reflect/ or src/superclaude/skills/sc-reflect-protocol/, none to tests/cli/reflect/test_verdict_mapping.py); edit src/superclaude/ and never the .claude/ copies. cluster.py and card_convert.py are not allowed files and import findings_v2._check_citation (card_convert.py also imports findings._ID and findings.flat); tests/review/test_review_cluster.py:794 pins what cluster.py imports: keep every one of those names importable and do not rename findings private helpers. The shared citation check stays advisory; do not add a hard-fail parameter. Stop rule: if the stoprule round-trip test cannot pass, do not reword issue 520's AC1b and do not decide a card. Diff budget under 800 changed lines. Post nothing on any issue; touch nothing on issues 550, 877, 733, 734 or 890; delete no worktree or branch.
Start sha: 2380066cb278828a75ce1b737ef42394ec1cefed
Diff against the start snapshot: (the patch file /tmp/reflect-1002/diff-T5-1.patch, produced by `git diff 2380066cb278828a75ce1b737ef42394ec1cefed -- src tests`; the repository at /home/coder/workspaces/worktrees/IronClaude/issue-1002 is the tree under review)
Codegraph context: index_state: fresh checked_at: 2026-12-02T13:10:00Z worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1002. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change adds a constant and tests; no function signature changed, so no dependent is affected.Q2b: from_stoprule is new; merge_round, render_merged_report, capture, verdict and load keep their signatures; ledger_cmd.py and merge_cmd.py callers are unchanged.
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
