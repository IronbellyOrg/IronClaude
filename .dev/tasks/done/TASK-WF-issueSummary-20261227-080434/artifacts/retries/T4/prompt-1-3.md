9ff968863146264fa01eba1043d8d3b3306688eb
Review one task for spec compliance.

Task brief: T4, in .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/TASK-WF-issueSummary-20261227-080434.md: ## Task 4:Connect the scan to the review

Depends on: Task 3

Edit `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and add `Bash(superclaude secret-scan *)` to `allowed-tools`. Wave 0 runs `check`; when the command is missing or the library is not usable, the review uses today's steps unchanged and reports the scan as not run. Otherwise:

- Wave 1: `collect` replaces the diff command and the copy block. Order: diff and copies first; then the lead writes `names.txt` from the masked diff; then `collect` runs the name search. `inputs/metadata.json` holds neither the pull request title nor body (F1).
- Copies added in Waves 2 and 3 are made by `collect` too.
- The Wave 3 comparison compares fingerprints of the unmasked content that `collect` records in the manifest folder, not the two masked diffs, so a changed secret is still seen.
- In every mode the lead reads files and checks cited lines only in the numbered copies, without `codegraph_node`. The reviewer brief passes `manifest_path` and `checkout_is_reviewed: no` and says the same, also for local and snapshot reviews (M1).
- Every later text search by the lead, answers to reviewer questions included, runs through `collect`: no `git grep`, `git show` or content Grep on the checkout. The Wave 1 impact call is skipped, because it reads the checkout (M5).
- Scan hits become security findings graded High by default. They skip the excerpt match (the scanner gives the location) and are never dropped for having no visible text; a lead finding on the same line is merged into the hit. Context and removed hits are listed apart from added ones.
- Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file, naming in `--wrote` only files this run wrote (F5). Unless it exits 0, post nothing and set the run `partial` (M2). Under `--unattended`, `SKILL.md` and `auggie-review.md` say the coordinator does not post after a non-zero exit (F1).
- One always-present report header line `**Secret scan**:` with forms completed (N hits), not run (reason), failed, incomplete. Failed or incomplete makes the run `partial`; not run does not lower the status.

Change `src/superclaude/commands/auggie-review.md` and `refs/auggie-prompts.md` only where behavior changes, and update `tests/commands/test_auggie_review_engine.py`.

Covers: REQ-1854004, REQ-1854005, REQ-1854009

Acceptance criteria:
- Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, that searches go through `collect` (M5), that nothing is posted unless it exits 0 (M2), that the coordinator does not post after a non-zero exit and that saved metadata has no title or body (F1), that every mode reads only copies (M1), the four header forms and their status rules, and that review continues without the scanner.
- The existing eight-shape check stays. A clean scan is never worded as proof that there is no secret.
- An end-to-end test runs `collect`, interrupted and not, and finds no planted value in the evidence folder; a report made to quote one makes `outputs` exit non-zero (M7), after which the value is nowhere in the output folder (F1).
- `uv run pytest tests/commands tests/skills tests/agents tests/unit/test_cli_install.py tests/pr_submit/test_static_grep.py tests/evidence tests/review/test_review_handoff_safety.py tests/audit/test_credential_scanner.py -q`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
- The full suite `uv run pytest` passes and its result is recorded; it is started only after the coordinator agrees, and the task stays incomplete until then.
- Before landing, `/sc:auggie-review --snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`, then the same on a temporary file inside the worktree holding one fake secret made at run time, run from this worktree's project copies (`make sync-dev`, no install, its environment first on `PATH`). `./artifacts/t4-live.md` records that the project copies were the ones loaded (a run on the `~/.claude` copies does not count), a Secret scan line in both, one hit with the right line in the second, no Augment or Kingfisher program launch and no planted value in either report (M6).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:79
AC ids T4.AC1 to T4.AC7 are the acceptance criteria in order.
Global constraints: ## Constraints
- Nothing is added or installed until the owner approves the exact package: `kingfisher-secret-scanner` 1.7.5 (PyPI, Apache-2.0, Python 3.10 or later). Without that approval the run stops before Task 1.
- Never run the Kingfisher program, validate or revoke a found credential, make a scanner network call, or import or run reviewed code. The scan command may launch `git` and nothing else.
- No detected value is printed, logged, saved, or written into a task or evidence file. Values are held in memory only. Fake values in tests are built at run time from parts, as `tests/review/test_review_handoff_safety.py` does.
- `src/superclaude/agents/auggie-reviewer.md` is not changed (its body is locked by `tests/agents/test_agent_frontmatter_policy.py`).
- `.pre-commit-config.yaml` and `.secrets.baseline` are not changed.
- No installer change and no `superclaude install`. Generated `.claude/` copies are never staged.
- Exceptions to the source's allowed files: `src/superclaude/cli/secret_scan.py` and `src/superclaude/cli/main.py` (a skill script would not receive the package's dependencies).
Start sha: 9ff968863146264fa01eba1043d8d3b3306688eb
Diff against the start snapshot: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/artifacts/final-diff-T4.diff (from the start sha to the current files, new files in full); files: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md, src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md, src/superclaude/commands/auggie-review.md, tests/commands/test_auggie_review_engine.py, tests/commands/test_auggie_review_secret_scan_skill.py, tests/commands/test_auggie_review_secret_scan.py, tests/skills/test_worker_contract.py, src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md, docs/testing/release/G03-review-reflect.md. Checkout: /home/coder/workspaces/worktrees/IronClaude/issue-1854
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
