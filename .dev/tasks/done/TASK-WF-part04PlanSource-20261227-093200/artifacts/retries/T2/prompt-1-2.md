3b1cc87a48fe994291fb5bdcbb460f4ba32e934d
Review one task for spec compliance.

Task brief: T2 of /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part04PlanSource-20261227-093200/TASK-WF-part04PlanSource-20261227-093200.md (section "## Task 2"; read it there). Criteria: T2.AC1 no line in the four documents (README.md, docs/user-guide/mcp-servers.md, docs/user-guide/mcp-installation.md, docs/reference/mcp-server-guide.md) tells the reader to run `superclaude mcp --servers airis-mcp-gateway` or calls the gateway recommended or the default; T2.AC2 `make lint` and `make verify-sync` end with exit code 0, and tests/cli/test_verify_sync_hooks.py and tests/core/test_project_claude_md_absolute_rules.py pass; ./artifacts/t2-checks.md is their evidence summary. The task body also asks: the mcp-servers.md section says the setup is off, that an earlier install is left as it is and how `docker compose down` stops it; one CHANGELOG.md entry at the top of `## [Unreleased]` with the given title.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: 3b1cc87a48fe994291fb5bdcbb460f4ba32e934d
Diff against the start snapshot: run is not available to you; the changed files are README.md (the one AIRIS bullet near line 242), docs/user-guide/mcp-servers.md (section "## Unified MCP Gateway (Alternative Setup)"), docs/user-guide/mcp-installation.md (line 89, the gateway table row and the removed prerequisite bullet), docs/reference/mcp-server-guide.md (the gateway bullet and the npm prerequisite bullet) and CHANGELOG.md (a new entry under `## [Unreleased]`). Evidence files are in the plan folder's artifacts/.
Codegraph context: index_state=stale; checked_at=2026-12-27T09:48:39Z; worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1766; projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1766; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): docs/user-guide/mcp-installation.md line 89 only: "The install branch then offers the gateway first (default `g`); option `0`" became "The install branch then asks for a selection and has no default; choice `g` only reports that the gateway setup is off; option `0`".
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=docs/user-guide/mcp-installation.md:89 anchor=calls the gateway recommended or the default chk=y,n,n,n family=gateway-called-default fix=Rewrite the sentence so it says the menu has no default and that choosing g only reports that the setup is off. first=A1 origin=inherited: the document still calls g the default of the install menu. ; F1.2 sev=blocking trigger=B2 ac=T2.AC1 at=docs/user-guide/mcp-installation.md:89 anchor=src/superclaude/cli/install_mcp.py:1310 chk=n,y,n,n family=gateway-called-default fix=Same edit as F1.1. covers="name it recommended or the default" first=A1 origin=inherited: the stated default g is false.
Saved-probe re-check hit locations (may be empty): docs/user-guide/mcp-installation.md:89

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
