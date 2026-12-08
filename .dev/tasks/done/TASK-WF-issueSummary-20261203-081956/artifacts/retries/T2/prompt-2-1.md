d71ef6f6f2e75087ea8a3d0b4027912161595728
Review one task for spec compliance.

Task brief: Task 2 (id T2): Add the coordinator skill with a Wave 0 load step and the precedence rule. Depends on Task 1 (the loader `scripts/load-guide.sh`, already complete). Create `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` with frontmatter (`name: sc:coordinator-protocol`, a one-line `description`, `allowed-tools` limited to `Bash(bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*)`, `Bash(bash .claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*)` and `Read`) and a numbered-wave body whose first wave is Wave 0, followed by a `## Boundaries` section. Create `src/superclaude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md` holding the Wave 0 rules: Wave 0 runs `load-guide.sh` once, before any Run lookup, `task-create`, `worker-start` or `dispatch`; every later wave in `SKILL.md` states in its first line that it starts only after Wave 0 succeeded. Exit 3 or 4 stops startup: the coordinator dispatches nothing, reports `E-COORD-NO-GUIDE` and the reason to the person (the escalation step L5 of the coordinator rules in `~/.claude/WORKER-CONTRACT.md`), and does not retry in a loop. On success the coordinator follows the guide's supervised loop, task-spec requirements and completion accounting, and keeps the text in context only; it never writes it to a file. Precedence: `~/.claude/WORKER-CONTRACT.md` and the approved plan override any broader permission in the guide. The reference names the three rules that must survive a guide update: the `Run rule` (reuse the project's one Run; never `run-create` on the guide's example), `WC-8` and `WC-13` (no `worker-start`, `dispatch` or `task-create` from a worker, no worker fan-out), and the closed per-step verbs the plan allows. Open check, recorded as UNVERIFIED: whether `launch-level-guard.sh` accepts `orca skills get` for a standing coordinator. The reference quotes no sentence of Orca's guide.
AC ids:
T2.AC1: `SKILL.md` and `refs/wave-0-load-guide.md` exist under `src/superclaude/skills/sc-coordinator-protocol/`; Wave 0 is the first wave heading and the first Bash command it names is `load-guide.sh`.
T2.AC2: The reference contains `E-COORD-NO-GUIDE`; the labels `Run rule`, `WC-8` and `WC-13` that it names each exist in `src/superclaude/core/WORKER-CONTRACT.md` (checked by Task 4). `E-COORD-NO-GUIDE` is not required there.
T2.AC3: `make sync-dev` copies the skill to `.claude/skills/sc-coordinator-protocol/` and `make verify-sync` passes; nothing under `.claude/` is staged.
Global constraints: No copy, excerpt or paraphrase of Orca's guide is stored under `src/superclaude/skills/sc-coordinator-protocol/` or `tests/`; the guide text lives only in the loader's standard output at run time. The skill directory name and the Wave 0 reference name are provisional until issue 782 lands; follow the layout of `src/superclaude/skills/sc-sweep-protocol/SKILL.md` (frontmatter, `## Boundaries`) and the `refs/` convention of `src/superclaude/skills/sc-workflow-protocol/`. The refusal code `E-COORD-NO-GUIDE` is provisional until issue 783 names its row; it lives only in the loader and the Wave 0 reference, never in the worker contract. Do not edit `src/superclaude/core/WORKER-CONTRACT.md` or `src/superclaude/hooks/scripts/launch-level-guard.sh`. Skill files name other installed primitives by installed path only (for example `~/.claude/WORKER-CONTRACT.md`), never by a `src/superclaude/` path. Do not add a coordinator command, Run startup logic (issue 786) or per-step verb lists (issue 787). Do not touch the Coder repository, and do not create or comment on a GitHub issue. Edit distributable primitives under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
Start sha: d71ef6f6f2e75087ea8a3d0b4027912161595728
Diff against the start snapshot: Two new untracked files, the only files changed by this task: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and `src/superclaude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md` (full contents are the diff; read them from disk at those paths). Evidence for T2.AC3 (the orchestrator ran `make sync-dev` then `make verify-sync`): the output ended `✅ All components in sync.`; `.claude/skills/sc-coordinator-protocol/` now holds `SKILL.md`, `refs/` and `scripts/load-guide.sh`; `git check-ignore` reports the `.claude/` copy as ignored; nothing is staged. Codegraph context: index_state: unresolved; checked_at: 2026-12-03T08:26Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-785. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (Q2b ran on the Grep/Read floor; no other file names the skill yet).
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index 48a51914b..bf56a0f16 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -19,7 +19,7 @@ bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh
 In a development checkout, run `bash .claude/skills/sc-coordinator-protocol/scripts/load-guide.sh` instead. The full rules, the exit codes and the precedence rule are in `refs/wave-0-load-guide.md` (installed at `~/.claude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md`; project copy `.claude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md`). Read that file now.
 
 - Exit 0: the guide text is on standard output; keep it in context only and go to Wave 1.
-- Exit 3 or 4: stop here. Do not start any worker. Report `E-COORD-NO-GUIDE` and the reason to the person.
+- Exit 3 or 4: stop here. Do not start any worker. Report the refusal code named in the reference, with the reason, to the person.
 
 ## Wave 1 — Follow the guide under the precedence rule
 
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-coordinator-protocol/SKILL.md:22 anchor="it lives only in the loader and the Wave 0 reference, never in the worker contract" chk=n,n,n,y family=refusal-code-placement fix=Refer to the refusal code defined in the Wave 0 reference instead of repeating its literal value first=A1 origin=new: The skill body duplicates the provisional refusal code outside its permitted locations. (Reviewer called it a non-blocking note; the parent derives severity from the answers: constraint=y with an anchor whose words are in the plan Constraints, so blocking.)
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
