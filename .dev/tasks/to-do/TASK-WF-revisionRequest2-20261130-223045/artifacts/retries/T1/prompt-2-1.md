67aa45518877e471192437beb0e74787e76a15f7
Review one task for spec compliance.

Task brief: ## Task 1: Set up the hash tooling, the second-baseline header line and the map of changed cited files
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 32 to 43 (the heading above to the line before the next heading); read it there. Writes: `header`, `./artifacts/section-hashes.sh`, `./artifacts/draft-hashes.txt`, `./artifacts/changed-cited-files.tsv`, `./artifacts/change-feed.md`.
Its acceptance criteria, with their ids in source order:
T1.AC1: `./artifacts/draft-hashes.txt` holds a `T0` line whose `whole=` equals the original hash and a `T1` line equal to the script's output on the draft as it now stands.
T1.AC2: `./artifacts/changed-cited-files.tsv` lists every path of the intersection with its commits and citing sections; it names at least `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/stage_predicates.py` and `src/superclaude/core/WORKER-CONTRACT.md`, each with its gap sections.
T1.AC3: The `header` section holds the post-baseline line with the pin and its status line is byte-equal to the original.
T1.AC4: Only the `header` section differs from the original draft (the other 25 of the 26 section hashes of `T1` equal those of `T0`).
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 67aa45518877e471192437beb0e74787e76a15f7
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T1-diff-2-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/761/gap-coverage-761.draft.md b/.dev/issues/761/gap-coverage-761.draft.md
index 3043a3279..ae3ff412d 100644
--- a/.dev/issues/761/gap-coverage-761.draft.md
+++ b/.dev/issues/761/gap-coverage-761.draft.md
@@ -7,7 +7,7 @@ status: draft, not approved. STOP at G2: no git add, commit, push, comment or fi
 author: clayphi
 gh read time (UTC): 2026-11-29T03:25:57Z
 baseline IronClaude: `integration` at `44e877319`
-post-baseline reads: IronClaude origin/integration at `02076ed80ce47ac078d15bfacec47827b6722953` (fetched 2026-11-30T21:15Z and again 2026-11-30T22:42Z, the tip did not move; 40 commits after `44e877319`; read with `git show` and
+post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bfacec47827b6722953 (fetched 2026-11-30T21:15Z, 40 commits after 44e877319; read with git show and git grep; line numbers elsewhere in this document stay 
 baseline Coder: `main` at `0aaf1143c87726fd5fef7dfa224ee8fc088dedbc` (read with `gh api repos/IronbellyOrg/Coder/commits/main`; commit date 2026-11-27T21:56:45Z)
 baseline IronFlow: clone HEAD `a04c2754`, branch `docs/agent-work-coordinator-spec` (value taken from the enrichment section 0, not re-read in this task; the Iteration 4 plan folder is untracked and `volatile`)
 baseline details (re-read in Task 2; every read of that task ran between 2026-11-29T03:29Z and 03:36Z, and a register row gives the minute of its read):
diff --git a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
index 64bfe1989..6bd717a6e 100644
--- a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
+++ b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
@@ -1,2 +1,3 @@
 T0 whole=b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c section:header=c69f833d915eecd37ca4080621e1aedb080dd1d6760c390d79f825e6c24a2ea8 section:register=94bbd7b14ae3cd725eb2f7d6ba3370295b944bda24d443dadf57e566db
 T1 whole=b6e0bbeaa31b10a6b5a7e7512a91065f8a42c8a98f5e21e82ecd156c2b00481c section:header=25aaf30bfd9a6b73adcbf32c69ec03c19ea90dd3a02c57e117a20b1653e458a6 section:register=94bbd7b14ae3cd725eb2f7d6ba3370295b944bda24d443dadf57e566db
+T1 whole=822d158752372c36eb593819bea2d6674bd775c06ace2cae2b5b7e0d15c93a8c section:header=313cafc0b693cc3460ec7d37eceae2998c79f35bbc1805f64bfb8f3f7cddf5c5 section:register=94bbd7b14ae3cd725eb2f7d6ba3370295b944bda24d443dadf57e566db
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:10 anchor="Add to the `header` section one line after the line that starts `baseline IronClaude:`: `post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bfacec47827b6722953 (fetched 2026-11-30T21:15Z, 40 commits after 44e877319; read with git show and git grep; line numbers elsewhere in this document stay at 44e877319)`" chk=n,n,n,y family=instructed-text-drift fix=Replace draft line 10 with the instructed line exactly (remove the inserted clause "and again 2026-11-30T22:42Z, the tip did not move" and the added backticks), recompute and rewrite the T1 line of draft-hashes.txt and update the T1 change-feed record covers="Add to the `header` section one line" first=A1 origin=new: the task gives the exact text of the line, the draft line differs (an added clause and added backticks); the added claim is true.
Saved-probe re-check hit locations (may be empty): 10:post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bf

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
