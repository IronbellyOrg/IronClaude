81c2ef3dd486599dae2d752bbe4812e76638a3d5
Review one task for spec compliance.

Task brief: ## Task 1: Record what the dependencies shipped and fix the test depth

Run `git fetch origin`, then for each of RP-5 (pull request 1068, branch `ironbelly/issue-1002`), RP-6 (1070, `ironbelly/issue-1003`), RP-9 (1072, `ironbelly/issue-1006`) and RP-10 (1073, `ironbelly/issue-1007`) read the pull request state with `gh pr view <number> --repo IronbellyOrg/IronClaude --json state,mergedAt` and, when merged, the names it shipped on `origin/integration`. Check these specific names with `git grep` on `origin/integration`: `GRADING_STATEMENT`, `check_citation_file` and `check_finding_citations` in `src/superclaude/cli/review/findings.py` (RP-5 plan); a `panel` value in the `--t2-engine` line of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 3.1 and a `**Panel-mode steps` block in section 4.3a (RP-10 plan); `tests/cli/reflect/test_panel_engine.py`. Record which template each caller names today: spec-panel's loop prompt `src/superclaude/rules/prompts/document_review_loop_prompts.md` section "Review panel" passes no `--template`, so it gets the packaged default that `src/superclaude/cli/review/data/review-default.json` selects (`wonsol` on `ef96fe409`); reflect's shadow step 1 in `SKILL.md` section 4.3a passes `--template @reflect-pre`. Also record whether `ledger.merge_round` (`src/superclaude/cli/review/ledger.py`) accepts a findings-v2 block on `origin/integration` (today it parses findings-v1 only), and what form `GRADING_STATEMENT` has if it exists (prose text or structured data). State in the note which template each caller resolves at the checked commit against the owner decision d5 (both must resolve `wonsol`). Spec-panel resolves `wonsol` today. Reflect's shadow step names `reflect-pre`; that difference belongs to RP-10 (issue 1007), so record it as the reason leg B waits for issue 1007 and do not ask a question about it. Write `./artifacts/dependency-checkpoint.md` with a table (dependency, state, names found, which test legs it unlocks) and the decision: each leg of Tasks 2 and 3 either runs for real or is written as waiting, naming issue 1002 or 1007.

Acceptance criteria:
- `./artifacts/dependency-checkpoint.md` exists, carries the commit SHA it was read at, and has one row each for issues 1002, 1003, 1006 and 1007 with state taken from the `gh pr view --repo IronbellyOrg/IronClaude` output and `git grep` hits, not from this plan.
- The note names the template each caller resolves at that commit, says whether each one is `wonsol` (owner decision d5), and says whether `merge_round` accepts findings-v2.
- The note lists every test leg as `runs for real`, `waits for issue 1002` or `waits for issue 1007`, matching the decision used by Tasks 2 and 3.

AC ids (cite as T1.ACk):
T1.AC1: `./artifacts/dependency-checkpoint.md` exists, carries the commit SHA it was read at, and has one row each for issues 1002, 1003, 1006 and 1007 with state taken from the `gh pr view --repo IronbellyOrg/IronClaude` output and `git grep` hits, not from this plan.
T1.AC2: The note names the template each caller resolves at that commit, says whether each one is `wonsol` (owner decision d5), and says whether `merge_round` accepts findings-v2.
T1.AC3: The note lists every test leg as `runs for real`, `waits for issue 1002` or `waits for issue 1007`, matching the decision used by Tasks 2 and 3.
Global constraints: ## Constraints
- Only two repo paths may change: `tests/review/test_review_cross_caller.py` (new) and `docs/reference/review-panel-callers.md` (existing, from pull request 1058). The task package under `.dev/tasks/` and its `./artifacts/` folder are not counted: they are always staged. Nothing under `src/superclaude/` changes. A failure that needs a production change goes back to RP-5 (issue 1002), RP-6 (issue 1003) or RP-10 (issue 1007) and is reported, not fixed here.
- Do not fake the missing pieces and do not build them. At plan time RP-5 (pull request 1068), RP-6 (1070), RP-9 (1072) and RP-10 (1073) are open plan-only pull requests; reflect on `origin/integration` rejects `--t2-engine panel` and defaults to `legacy`. A mocked, skipped or text-only check is never reported as completed cross-caller evidence.
- Owner answer D2-b (https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557): workflow keeps calling reflect with defaults. Add no explicit panel flag leg and no Wave 4R change. Issue 520 acceptance item 4 stays "not covered until reflect's default changes".
- Mocks may stand in for model output only. They never replace template resolution or finding parsing, the two boundaries under test.
- Keep reflect's stable contract 1.9.0 and its verdict expectations untouched (`tests/cli/reflect/test_verdict_mapping.py` keeps at least 38 `def test_` lines).
- Every `gh` command in this plan passes `--repo IronbellyOrg/IronClaude` (project rule: a fork's `gh` can default to the upstream parent). Never stage anything under `.claude/`. Post nothing on any issue; delete no worktree or branch.
- `./artifacts/` always means the artifacts folder inside this task package, never the project-root `artifacts/` folder.
- Owner decision d5 "wonsol" (given in chat to the coordinator, 2026-12-02): the cross-caller test asserts that spec-panel and the reflect panel engine both resolve `wonsol`; the reflect shadow's `reflect-pre` difference is an RP-10 matter, not the test's. There is no open template question for this issue.
- Owner approval (via the coordinator, 2026-12-02): live model runs that are part of this plan are always approved, with no extra go needed. This plan contains none. `/sc:implement` waits for the coordinator's send.
Start sha: 81c2ef3dd486599dae2d752bbe4812e76638a3d5
Diff against the start snapshot: NEW FILE .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-100939/artifacts/dependency-checkpoint.md (full contents, line-numbered):
1: # Dependency checkpoint for issue 1009 (RP-12)
2: 
3: Read at `origin/integration` commit `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56` (fetched 2026-12-02, after pull requests 1064 and 1067 merged). State from `gh pr view <n> --repo IronbellyOrg/IronClaude` and `git grep` on that ref.
4: 
5: | Issue | Pull request | State | Names looked for on integration | Found | Test legs it unlocks |
6: |---|---|---|---|---|---|
7: | 1002 (RP-5) | 1068, branch `ironbelly/issue-1002` | OPEN, not merged | `GRADING_STATEMENT`, `check_citation_file`, `check_finding_citations` in `src/superclaude/cli/review/findings.py` | none (0 hits each) | leg C-joint and leg D wait for issue 1002 |
8: | 1003 (RP-6) | 1070, branch `ironbelly/issue-1003` | OPEN, not merged | (loop prose; no name the test reads) | n/a | nothing in this test depends on it |
9: | 1006 (RP-9) | 1072, branch `ironbelly/issue-1006` | OPEN, not merged | (shared telemetry; no name the test reads) | n/a | nothing in this test depends on it |
10: | 1007 (RP-10) | 1073, branch `ironbelly/issue-1007` | OPEN, not merged | a `panel` value on the `--t2-engine` line of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 3.1, a `**Panel-mode steps` block in section 4.3a, `tests/cli/reflect/test_panel_engine.py` | none: section 3.1 line 87 still reads `--t2-engine legacy \| shadow` and rejects `panel`; no `**Panel-mode steps` block; the test file does not exist | leg B waits for issue 1007 |
11: 
12: ## Templates each caller resolves today (owner decision d5: both must resolve `wonsol`)
13: 
14: - spec-panel: `src/superclaude/rules/prompts/document_review_loop_prompts.md` section "Review panel" passes no `--template`, so it gets the packaged default that `src/superclaude/cli/review/data/review-default.json` selects: `{"schema": "review-default/1", "template": "wonsol"}`. It resolves `wonsol`. Leg A asserts this.
15: - reflect: the only resolve step in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` is shadow step 1 (line 340), which passes `--template @reflect-pre`. That is not `wonsol`. Owner decision d5 treats this as an RP-10 matter, not the test's (the merged RP-4 plan, `.dev/research/review-panel-unify/rp-4-unification-plan.md` row d5, says the difference "is to be removed by RP-10 and RP-12"; this issue may only change the test and the caller document, so only RP-10 can remove it). Leg B therefore waits for issue 1007: it reads the reflect `panel` engine's own resolve command once RP-10 has merged and asserts `wonsol` for it too; it never reads the shadow's `reflect-pre` as a result.
16: 
17: ## Merge route and grading statement
18: 
19: - `ledger.merge_round` (`src/superclaude/cli/review/ledger.py`, line 128) still calls `fnd.parse_block` (findings-v1). It does not accept a findings-v2 block on `origin/integration`. Leg C therefore has a spec-panel half (through `review merge`, runs today) and a reflect half (`findings_v2.parse_block` plus `review cluster`, runs today); the joint merge of both into one ledger (leg C-joint) waits for issue 1002.
20: - `GRADING_STATEMENT` does not exist on integration, so its form (prose or structured data) is not known yet. Leg D waits for issue 1002.
21: 
22: ## Test legs and their decision
23: 
24: | Leg | Decision |
25: |---|---|
26: | A: spec-panel resolution is `wonsol` | runs for real |
27: | B: reflect `panel` engine resolution is `wonsol` and equals leg A | waits for issue 1007 |
28: | C spec-panel half (findings-v1 through `review merge`) | runs for real |
29: | C reflect half (findings-v2 through `parse_block` and `review cluster`) | runs for real |
30: | C-joint (both reports into one ledger) | waits for issue 1002 |
31: | D (four grading-rule cases) | waits for issue 1002 |
32: | E (STATIC: workflow uses reflect defaults, reflect default is `legacy`; issue 520 item 4 not covered) | runs for real |
33: 
34: Evidence: the command output behind every state above is saved in `./artifacts/t1-checks.log` (the JSON status of each of the four plan-only requests, the grep results with their exit codes, the tree listing, and the two resolve lines).

NEW FILE .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-100939/artifacts/t1-checks.log (full contents, line-numbered):
1: # T1 command output (read 2026-12-02, origin/integration 213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56)
2: $ gh pr view 1068 --repo IronbellyOrg/IronClaude --json number,state,mergedAt,headRefName
3: {"headRefName":"ironbelly/issue-1002","mergedAt":null,"number":1068,"state":"OPEN"}
4: $ gh pr view 1070 --repo IronbellyOrg/IronClaude --json number,state,mergedAt,headRefName
5: {"headRefName":"ironbelly/issue-1003","mergedAt":null,"number":1070,"state":"OPEN"}
6: $ gh pr view 1072 --repo IronbellyOrg/IronClaude --json number,state,mergedAt,headRefName
7: {"headRefName":"ironbelly/issue-1006","mergedAt":null,"number":1072,"state":"OPEN"}
8: $ gh pr view 1073 --repo IronbellyOrg/IronClaude --json number,state,mergedAt,headRefName
9: {"headRefName":"ironbelly/issue-1007","mergedAt":null,"number":1073,"state":"OPEN"}
10: $ git grep -c GRADING_STATEMENT origin/integration -- src/superclaude/cli/review/findings.py
11: exit=1 (1 means no match)
12: $ git grep -c check_citation_file origin/integration -- src/superclaude/cli/review/findings.py
13: exit=1 (1 means no match)
14: $ git grep -c check_finding_citations origin/integration -- src/superclaude/cli/review/findings.py
15: exit=1 (1 means no match)
16: $ git grep -n -e '--t2-engine' origin/integration -- SKILL.md (first hit)
17: origin/integration:src/superclaude/skills/sc-reflect-protocol/SKILL.md:87:- `--t2-engine legacy | shadow` — Tier 2 engine for UC-1 (default `legacy`; read only at the start of Wave 3 and only when the final tier is 2; see §4.3a). `panel` is rejected with `"--t2-engine panel ships in Stage 3; use legacy or shadow."`; any other value STOPs. With `legacy` the panel code is never called.
18: $ git grep -c 'Panel-mode steps' origin/integration -- SKILL.md
19: exit=1 (1 means no match)
20: $ git ls-tree origin/integration tests/cli/reflect/test_panel_engine.py tests/review/test_review_cross_caller.py
21: (empty output means neither file exists)
22: $ git grep -n parse_block origin/integration -- src/superclaude/cli/review/ledger.py
23: origin/integration:src/superclaude/cli/review/ledger.py:128:        parsed = fnd.parse_block(rv["text"])
24: $ git show origin/integration:src/superclaude/cli/review/data/review-default.json
25: {"schema": "review-default/1", "template": "wonsol"}
26: 
27: $ git grep -n 'review panel resolve' origin/integration -- document_review_loop_prompts.md SKILL.md
28: origin/integration:src/superclaude/rules/prompts/document_review_loop_prompts.md:70:Run each review with the reviewers that `superclaude review panel resolve --run-id <loop id> --kind <first or re-review>` prints (a panel for a first review, one reviewer for a re-review by default): each in a fresh context with the same brief, n
29: origin/integration:src/superclaude/skills/sc-reflect-protocol/SKILL.md:340:1. **Resolve and freeze.** Run `superclaude review panel resolve --template @reflect-pre --run-id <reflect run id> --kind first --env anthropic-only --hard-exclude-class <executor class> --strict-distinct` and keep its stdout. Executor class unknown (`exe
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
