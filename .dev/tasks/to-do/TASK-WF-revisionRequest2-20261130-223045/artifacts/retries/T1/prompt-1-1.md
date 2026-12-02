67aa45518877e471192437beb0e74787e76a15f7
Review one task for spec compliance.

Task brief: ## Task 1: Set up the hash tooling, the second-baseline header line and the map of changed cited files

Writes: `header`, `./artifacts/section-hashes.sh`, `./artifacts/draft-hashes.txt`, `./artifacts/changed-cited-files.tsv`, `./artifacts/change-feed.md`.

Write `./artifacts/section-hashes.sh`, a bash script that takes the draft path and prints `whole=<sha256> section:<id>=<sha256> ...` for the 26 section ids of the Constraints (`header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end`) using the section hash rule given there. Run it on the draft and check that the `whole=` value equals `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c` and that the `header` value equals `c69f833d915eecd37ca4080621e1aedb080dd1d6760c390d79f825e6c24a2ea8`; if either differs, stop for Clay. Write the first line `T0 <that output>` to `./artifacts/draft-hashes.txt`. Run `git fetch origin` and `git rev-parse origin/integration`; the pin is `02076ed80ce47ac078d15bfacec47827b6722953`: if `origin/integration` has moved past it, run `git log --oneline <pin>..origin/integration` and `git diff --name-only <pin> origin/integration`, and if any path the draft cites is in that list, stop for Clay with the list; if no cited path changed, keep the pin and record the newer commit in the feed. Build `./artifacts/changed-cited-files.tsv`: take every repo-relative path the draft cites in backticks (the 225 paths of `grep -o` over the draft), intersect it with `git diff --name-only 44e877319 <pin>`, and for each path in the intersection write one tab-separated row `path<TAB>commit(s) that changed it between the baseline and the pin<TAB>the gap-N sections and the register rows that cite it` (find the sections by `grep -n` of the path against the section line ranges that `grep -n` gives for the opening marker lines). Add to the `header` section one line after the line that starts `baseline IronClaude:`: `post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bfacec47827b6722953 (fetched 2026-11-30T21:15Z, 40 commits after 44e877319; read with git show and git grep; line numbers elsewhere in this document stay at 44e877319)`. Do not touch the status line or the scope line of the header. Append the `T1` hash line.

Acceptance criteria:
T1.AC1: `./artifacts/draft-hashes.txt` holds a `T0` line whose `whole=` equals the original hash and a `T1` line equal to the script's output on the draft as it now stands.
T1.AC2: `./artifacts/changed-cited-files.tsv` lists every path of the intersection with its commits and citing sections; it names at least `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/stage_predicates.py` and `src/superclaude/core/WORKER-CONTRACT.md`, each with its gap sections.
T1.AC3: The `header` section holds the post-baseline line with the pin and its status line is byte-equal to the original.
T1.AC4: Only the `header` section differs from the original draft (the other 25 of the 26 section hashes of `T1` equal those of `T0`).
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 67aa45518877e471192437beb0e74787e76a15f7
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T1-diff-1-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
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
