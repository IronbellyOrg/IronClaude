7777779c6e38e8848c90d355b2268247857f0e89
Review one task for spec compliance.

Task brief: Task 4: Write the pending items file. Create `.dev/issues/755/run-policy-open-items.md` listing what this plan does not do, each with what resolves it and what each answer would do: (a) The owner's decision on the three existing Runs `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85` (keep, merge or leave). (b) The disposable `run-use` test (what throwaway project and workers it needs, the exact read-only observations to record, and that it needs the owner's grant). (c) The six high-severity items from the debate, each in plain words: a stopped coordinator wait still leaves questions unread (INV-001); a coordinator bound to no Run after a restart (INV-003); `run-use` after restart losing queued messages (INV-007); a rollover leaving the old Run's workers writing to an unwatched inbox (INV-008); a question waiting for the person possibly holding the rest of its batch, with the contract silent (INV-022); nothing stopping a coordinator or person from running `run-create` (INV-030). (d) Code not built and outside this plan: the stray-Run detector with its baseline (the bound Run plus Runs already in the ledger when the rule ships), the unread-question age check, `/sc:closeout` passing `--run`, and an observer that reads more than one Run. It names no Orca command that creates or switches a Run in a live session.
Acceptance criteria:
T4.AC1: `.dev/issues/755/run-policy-open-items.md` exists, names all three Run ids, the owner grant the `run-use` test needs, and all six INV items.
T4.AC2: The file lists the four unbuilt code items as not built.
T4.AC3: The file contains no instruction to run `run-create` or `run-use` outside a disposable project.

Global constraints:
- Change no other contract rule text; the new subsection is the only edit to `src/superclaude/core/WORKER-CONTRACT.md`.
- Edit only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and files under `.dev/issues/755/`; never stage or hand-edit anything under `.claude/`.
- No Orca call is made and no Run is created or switched by this plan; the `run-use` test and the owner decision on the three existing Runs stay pending.
- The contract text states only duties a coordinator can follow today. The stray-Run detector, the unread-question age check, a Run-aware `/sc:closeout` and a multi-Run observer are code changes outside this plan; they are recorded in Task 4 as not built and never described in the contract as existing.
- The debate behind the decision is in `.dev/issues/755/run-policy-debate/merged-recommendation.md`; Task 1 and Task 4 take their facts from it and keep its UNVERIFIED labels.

Start sha: 7777779c6e38e8848c90d355b2268247857f0e89

Diff against the start snapshot: New untracked file `.dev/issues/755/run-policy-open-items.md` (absent from the start tree); read its full current contents from disk at that path. Codegraph context: index_state=fresh, checked_at=2026-12-01T06:26:37Z, worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-755, projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-755. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no symbol definition changed, so there are no dependents outside the touched set.

Delta diff from the previous reviewed tree (empty on the first review): in `.dev/issues/755/run-policy-open-items.md` line 11 changed from "The coordinator binds to the kept Run with `run-use`; the other two stay in the ledger and the stray-Run check, once built, treats them as the baseline" to "The coordinator is bound to the kept Run once the owner grants it; the other two stay in the ledger and the stray-Run check, once built, treats them as the baseline". No other line changed.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T4.AC3 at=.dev/issues/755/run-policy-open-items.md:11 anchor="It names no Orca command that creates or switches a Run in a live session." chk=n,n,n,y family=live-session-run-command fix=reword line 11 to say the coordinator is bound to the kept Run once the owner grants it, with no command name first=A1 origin=new: line 11 names `run-use` for the live coordinator rather than only in the disposable-project context.

Saved-probe re-check hit locations (may be empty): `run-use` or `run-create` appears at lines 15, 17, 29 and 32 of `.dev/issues/755/run-policy-open-items.md` (line 11 no longer matches).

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
