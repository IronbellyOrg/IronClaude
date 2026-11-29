c45e9135d22589df0febf7575b6e44c0a0ceebb9
Review one task for spec compliance.

Task brief: Task 3: Document failover attribution and the small agent-file pilot

Depends on: Task 2

Update only the route/policy/failover-attribution sections of docs/reference/model-aliases.md and src/superclaude/skills/ccsession-tag/MODEL-TIERS.md. The broader alias-reference refresh stays with issue 922; do not restate stale exports as current evidence. Update only the gateway environment note in src/superclaude/cli/review/data/review-tiers.default.json for the chosen route and availability caveat, preserving schema/model lists. If the note changes the packaged tier hash, update only that hash in tests/review/fixtures/panel-golden-packaged-tiers.json and run tests/review/test_review_panel_reflect_profile.py, tests/review/test_review_panel_exclusion.py, tests/review/test_review_panel.py and tests/review/test_review_cli.py. M2: Explain approved data locations and mark reserved eval slots conditional and unverified, not built; cite the campaign storage design without inventing a shipped framework location.

Choose three maintained pilot models (GPT-6.1 Sol, GPT-6.1 Terra, Muse Wonder 1.0), plus optional Muse Ember 1.0 only after a smoke check, at most two configurations. Decide is the first consumer, not implemented here. Use scratch project agent-file attempts only; Task1's no-tier/smoke evidence is reused (M3). Record requested picker ID, resolved native request, observed served ID/source, effort/context, outcome and INVALID rule for every attempt in ./artifacts/t3-pilot.md. An undiscoverable definition or unavailable served evidence is explicitly unverified and unscored, never credited as a successful run. Note glm-5.4/qwen4-max smoke results or observed limitations honestly; their placement/window data belongs to issue 926.

M1: After the last scratch use, before make sync-dev, make verify-sync, make lint or final pytest, copy every scratch definition from Tasks1 and3 (including M3's optional probe) into ./artifacts/, confirm each copy, inspect references and remove only those active .claude/agents originals. Retain all intermediate evidence. No global agent definition is scratch or removed. Record exact paths and cleanup outcomes.


T3.AC1: Documentation agrees with tested policy/route, preserves alias-only skills/commands and named owner exceptions, says a named ID is not a pin, and describes request/served audit limits without promising a correlation guarantee missing in code. New scoring stops on unserved/substituted/unknown identity.
T3.AC2: The pilot is three models plus optional Ember and at most two configurations. Every attempted smoke call has requested-versus-served records; unsupported/unavailable cases are explicit and unscored. Full Decide matrix, per-role headless runner and eval framework remain out of scope.
T3.AC3: M1: All scratch definitions from both tasks remain under staged package artifacts; none remains active without a canonical source twin before sync checks. No scratch global definition was created. Run focused tests, make sync-dev, make verify-sync, make lint and uv run pytest; record actual outcomes and unrelated failures without claiming a pass.
T3.AC4: No runtime failover/access behavior, tier lists, production agent model fields or reflect defaults change. Review-tier data remains parseable and its fixture hash matches its consumers. M2's reserved entry remains qualified, without an existence requirement.
Global constraints: - Skills and commands retain alias-only frontmatter and existing per-call alias exceptions. Record the owner answer in the pull request as 'recommended answer applied, Clay can change it'. Preserve the story's Decided block. Never merge.
- No headless Claude, per-role subprocess runner, environment remapping, direct gateway/proxy HTTP probe, production agent migration, tier reordering, or reflect default change. Keep the three exact issue-worker pins and E-TIER-UNAVAILABLE behavior; keep opus on auggie-reviewer and eval-suite-author, sonnet on sc-bare-review.
- Do not change proxy fallback/access behavior. Production accepts silent failover. Eval scoring stops for unserved, substituted or unknown served identity; self-identification is not proof. Requested and observed served IDs are separate fields.
- Source changes use canonical files. Stage .dev/tasks and its artifacts, never generated .claude mirrors or .dev/issues. Scratch definitions use project .claude/agents only, never global agent folders, and remain outside canonical production agents.
- Use maintained picker IDs, not raw native model IDs, in agent frontmatter. M3 permits one additional gateway-listed routing alias only in a temporary no-tier probe file when no existing permitted smoke ID qualifies. The exception does not widen production policy. New GLM/Qwen placement and windows belong to issue 926; the headless hold remains.
Start sha: c45e9135d22589df0febf7575b6e44c0a0ceebb9
Diff against the start snapshot: Read /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t3-diff.patch and current delivery files: docs/reference/model-aliases.md; src/superclaude/skills/ccsession-tag/MODEL-TIERS.md; src/superclaude/cli/review/data/review-tiers.default.json; tests/review/fixtures/panel-golden-packaged-tiers.json; /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t3-pilot.md; /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t3-cleanup.log; all four files in /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/scratch/. Required check output is under artifacts/t3-focused.log, t3-sync-dev.log, t3-verify-sync.log, t3-lint.log, t3-full-pytest.log and t3-check-status.txt. Additional current check outputs are artifacts/t3-focused-final.log, t3-env-failures.log and t3-verification.txt. Task1 evidence reused by the task is artifacts/t1-run-records.json, not a retry file. Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-915; package root: /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956. Codegraph context: index_state: fresh; checked_at: 2026-11-29T02:51:47Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-915; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-915. call codegraph only when index_state: fresh, never to widen scope. Q2b: no production symbol behavior or signature changed; named-fallback/request/response bodies remain unchanged. The four named review consumer tests check the changed tier-file hash. Parent-persisted review destination: artifacts/t3-qa.md under the package.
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
