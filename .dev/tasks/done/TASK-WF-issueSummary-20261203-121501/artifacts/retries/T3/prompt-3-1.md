7932a66a0c97d1fc6cb7e5cf9ef0583815816f6c
Review one task for spec compliance.

Task brief: ## Task 3: Add the two fixtures

Depends on: Task 1

Create `tests/skills/fixtures/coordinator_return/normal.md` (a short run transcript ending with a filled block: `outcome: complete`, `pr` a number, `escalations: []`, `stop: null`) and `tests/skills/fixtures/coordinator_return/early_stop.md` (a transcript cut short that still ends with one block: `outcome: stopped`, `pr: null`, one escalation sentence, `stop` set to `E-COORD-NO-GUIDE`, a code of the SKILL.md error table). Each fixture has prose before the block and nothing after it.

Acceptance criteria:
- Both files exist, each holds exactly one fenced yaml block, and it is the last content in the file.

Global constraints: - This branch is stacked on the branch of pull request 1124 (issue 782), which already holds the coordinator skill layout: Wave 9 is a row of the wave table in `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its ref `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` is a scaffold. Edit that ref and that row; add no second final wave and no new template file.
- The 782 layout test `tests/skills/test_coordinator_protocol.py` binds the layout: every template is named by a wave and listed in `WRITING_WAVES`, a scaffold ref is at most 25 lines and says "Scaffolding", a built ref is at most 60 lines (`BUILT_WAVES`, `MAX_BUILT_REF_LINES`), each ref names an owning issue (`issue NNN`), carries a `Template:` line equal to its wave-table cell, and uses no dash characters (en or em), no git or gh write verb, no `src/superclaude/` path and no `E-` token missing from the SKILL.md error table. Keep every one of those rules.
- The block is a separate coordinator block in the closeout style (`src/superclaude/skills/sc-closeout-protocol/templates/result.md`). It is not the FR-26 JSON verb schema and not a copy of the closeout fields (no verdict, merge_commit, audit, entry or task keys).
- Do not add a `round` field (waits for issue 799) or a `Run id` field (waits for issue 786).
- The stop code is the one issue 783 defines; until it lands, name the codes already in the SKILL.md error table (`E-COORD-NO-GUIDE`, `E-COORD-NOT-A-PERSON-SESSION`, `E-COORD-REF-MISSING`, `E-COORD-TEMPLATE-MISSING`) and say the list is provisional.
- Edit only `src/superclaude/` and `tests/`. Run `make sync-dev` and stage the `src/` side only, never anything under `.claude/`. Installed primitives never name `src/superclaude/...` paths; use `~/.claude/skills/sc-coordinator-protocol/...` in skill text.
Start sha: 7932a66a0c97d1fc6cb7e5cf9ef0583815816f6c
Diff against the start snapshot: 
--- new untracked file tests/skills/fixtures/coordinator_return/early_stop.md (full contents) ---
Coordinator session for one issue, stopped early.

The loader of the Orca orchestration guide exited 3, so no worker was started.
The session stops and still prints the result block last:

```yaml
coordinator_return:
  issue: 1100
  pr: null
  outcome: stopped
  escalations: ["Orca guide: the guide command failed, so no worker started; check that the Orca CLI is installed, then start the coordinator again."]
  stop: E-COORD-NO-GUIDE
```

--- new untracked file tests/skills/fixtures/coordinator_return/normal.md (full contents) ---
Coordinator session for one issue, finished normally.

The worker report was read, the pull request 1200 was closed out by the person, and closeout settled the issue and the Orca task.
Nothing waits on a person. The result block is printed last:

```yaml
coordinator_return:
  issue: 1100
  pr: 1200
  outcome: complete
  escalations: []
  stop: null
```


Codegraph context
index_state: not-fresh
checked_at: see artifacts/codegraph.md
worktree_root: this worktree
projectPath: this worktree
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependents outside the diff were found beyond the tests named in the plan.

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
