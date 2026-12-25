eda2ee62c6c2fd15250ff62043271f03cd47c5c6
Review one task for spec compliance.

Task brief: Task 28 "Write the four briefs from the research and the output contract" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 28:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T28.AC1 (the skill test passes with the briefs present; the refs exist and are named; every `SECTIONS` heading; exactly the nine model headings; the reviewer brief's allowed keys equal `V1_FIELDS` plus `citations`; the `Read:` line form; the research practices; no eval-only switch strings; the fix map form and its example passes `findings.parse_fixmap`), T28.AC2 (research-light.md lists at least 8 candidates with install lines, the star-floor note and a "what no candidate does" section, recorded in ./artifacts/t28-research-check.md), T28.AC3 (the task result names the brainstorm folder that holds the debate). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (5.2, 6.3, 6.4) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (5). The parent observed after the fix: the skill tests 20 passed, the prepare tests passed, `make sync-dev` and `make verify-sync` pass. Check the changed instructions against the code that judges the replies (src/superclaude/cli/review/handoff/accept.py, contract.py, engine.py, assemble.py, src/superclaude/cli/review/findings.py, ledger.py). A brief that, followed as written, produces a reply the code rejects, or that asks for something the agent cannot do with what it is given, is a false claim.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: eda2ee62c6c2fd15250ff62043271f03cd47c5c6
Diff against the start snapshot: /tmp/review-issue1402/T28-diff-r2-1.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T28-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review):
F28.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:30 anchor=src/superclaude/cli/review/findings.py:542 chk=n,y,n,n family=anchor-not-unique fix=require a unique anchor and make empty-section bullets differ first=A1 origin=new: an anchor that occurs twice is matched at its first hit, so an insertion next to the second never counts as fixed.
F28.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:54 anchor=src/superclaude/cli/review/handoff/assemble.py:280 chk=n,y,n,n family=revise-critical-facts fix=revise mode must keep the checked quotes and add corrections after them first=A1 origin=new: the revise input has no facts list, so a reworded critical quote is refused with critical_missing.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md, reviewer-brief.md

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code or a recipe this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Number new findings from F28.5. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/`, `tests/` and `.dev/brainstorms/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
