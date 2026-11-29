df693f49e17b496e94dc21f6d644561102c6177b
Review one task for spec compliance.

Task brief: Task 2: Allow maintained model IDs on approved agent and data surfaces

Depends on: Task 1

Update tests/skills/test_model_alias_policy.py, reusing _frontmatter_model and existing pin-first checks. Keep existing tests, exact ISSUE_WORKER_PINS and alias/default guards. Add one explicit location rule for IDs naming src/superclaude/agents/, src/superclaude/cli/review/data/, and the conditional reserved src/superclaude/cli/eval/slots/ path. M2: this last entry is UNVERIFIED, not an established shipped destination: .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md storage layout puts campaign slots under .dev/evals/<campaign>/slots/ outside src; the reserved entry matters only if data later ships under src. Retain its boundary fixtures but require no folder-existence assertion and infer no replacement shipped location. Preserve existing launcher/protocol text exceptions without permitting skill/command frontmatter IDs. Derive maintained named picker IDs from repository model data through models.py assign_aliases, not an unrestricted prefix. Include supported gateway tier IDs and optional context suffix for ordinary agents; unknown/raw native IDs fail agent frontmatter. Both tier and named gateway text outside allowed locations are rejected.

M4: Add a separate exact-value map, keyed by src/superclaude/agents/auggie-reviewer.md and src/superclaude/agents/eval-suite-author.md, each opus, next to ISSUE_WORKER_PINS. Check it immediately after exact issue-worker pins and before generic allowance; add its own parametrized entry-existence tests. Its per-agent line is removed if that agent is removed. Do not put these names in ISSUE_WORKER_PINS or broaden text exceptions for them; no agent model changes.


T2.AC1: Regression fixtures accept existing aliases/inherit, known tier and maintained named picker IDs in agent files; reject unknown tier/name, raw native ID, and IDs in skill/command frontmatter. Exact pin mismatches still fail.
T2.AC2: M4: Either named opus agent changed to another alias or any ID fails the exact-value check. Deletion fails its existence check until its map entry is removed. The three issue-worker pins and their three entry checks remain unchanged.
T2.AC3: M2: Location fixtures cover agents, review data and the unverified reserved eval slots, reject neighboring paths and misleading file prefixes, and retain existing launcher/protocol text exceptions. The reserved directory need not exist.
T2.AC4: Existing reflect alias/default, Python-native-ID, cleanup audit pin and issue chain alias guards pass. Run uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py and tests/unit/test_ccsession_tiers.py; record actual output under ./artifacts/.
Global constraints: - Skills and commands retain alias-only frontmatter and existing per-call alias exceptions. Record the owner answer in the pull request as 'recommended answer applied, Clay can change it'. Preserve the story's Decided block. Never merge.
- No headless Claude, per-role subprocess runner, environment remapping, direct gateway/proxy HTTP probe, production agent migration, tier reordering, or reflect default change. Keep the three exact issue-worker pins and E-TIER-UNAVAILABLE behavior; keep opus on auggie-reviewer and eval-suite-author, sonnet on sc-bare-review.
- Do not change proxy fallback/access behavior. Production accepts silent failover. Eval scoring stops for unserved, substituted or unknown served identity; self-identification is not proof. Requested and observed served IDs are separate fields.
- Source changes use canonical files. Stage .dev/tasks and its artifacts, never generated .claude mirrors or .dev/issues. Scratch definitions use project .claude/agents only, never global agent folders, and remain outside canonical production agents.
- Use maintained picker IDs, not raw native model IDs, in agent frontmatter. M3 permits one additional gateway-listed routing alias only in a temporary no-tier probe file when no existing permitted smoke ID qualifies. The exception does not widen production policy. New GLM/Qwen placement and windows belong to issue 926; the headless hold remains.
Start sha: df693f49e17b496e94dc21f6d644561102c6177b
Diff against the start snapshot: Read the full patch at /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t2-diff.patch and actual delivery tests/skills/test_model_alias_policy.py in /home/coder/workspaces/worktrees/IronClaude/issue-915. Task2 touches only that test file. Codegraph context: index_state: fresh; checked_at: 2026-11-29T02:51:47Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-915; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-915. call codegraph only when index_state: fresh, never to widen scope. Q2b Grep/Read confirms scanner calls are inside the touched test file; graph reports no outside callers for the old scanner and only the test itself for the frontmatter guard. No production symbol changed. Parent-persisted report destination: artifacts/t2-qa.md under the package.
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
