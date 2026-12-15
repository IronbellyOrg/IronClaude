b7b3a2e896dbcb07d5ac4bacbcea0db9eea09685
Review one task for spec compliance.

Task brief: ## Task 5: Mark the conflict refs as running in the bound folder

Depends on: Task 2, Task 4

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` (21 lines that run git, and the three script starts at lines 27, 86 and 112) and `refs/conflict-intent.md` (five git lines and the evidence script start at line 19). Add one blockquote preamble at the top of each: under `--worktree` every command below runs in `$WT` (`git -C "$WT" <args>`, `make -C "$WT"`, `uv --directory "$WT" <subcommand>` for `uv run`, `uv lock` and `uv lock --check`; except the `<python>` call for `lock_trust_findings`, which follows the Worktree binding section of SKILL.md) (M-1), and `--worktree "$WT"` is appended to each start of `scripts/probe-merge.sh` and `scripts/finish-merge.sh` in `conflict-mechanical.md` (its preamble names only these two and says "the evidence script" for the third) and to the start of `scripts/collect-conflict-evidence.sh` in `conflict-intent.md` (the only ref that may name that file), as the `## Worktree binding` section of SKILL.md says. The preambles say "linked worktree" and never `git worktree` or `git rebase` (`tests/pr_submit/test_conflict_sync_protocol.py` lines 629 to 695 forbid both in the two refs and the three scripts). Do not reword the fenced commands themselves, add no fenced line to either ref and put no `~/.claude` path in a fenced line. The other refs (`augment-poll.md`, `ci-poll.md`, `detection-contract.md`, `finding-verify.md`) only mention `git remote get-url origin` for the `$REPO` lookup and need no preamble (`augment-poll.md` gets only the `--repo "$REPO"` edit of Task 2).

Acceptance criteria:
- Both refs open with the preamble, naming the three command classes; the one in `conflict-mechanical.md` names `probe-merge.sh` and `finish-merge.sh`, the one in `conflict-intent.md` names the evidence script.
- `uv run pytest tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_conflicts_core.py tests/pr_submit/test_static_grep.py -q` passes (core-pure refs stay free of `git` and `gh` tokens; these two refs are not in that set).

AC ids: T5.AC1 = Both refs open with the preamble, naming the three command classes; the one in `conflict-mechanical.md` names `probe-merge.sh` and `finish-merge.sh`, the one in `conflict-intent.md` names the evidence script.; T5.AC2 = `uv run pytest tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_conflicts_core.py tests/pr_submit/test_static_grep.py -q` passes (core-pure refs stay free of `git` and `gh` tokens; these two refs are not in that set).
Global constraints: ## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits, or adding a `never-worker` entry for an unavoidable new line (Task 4) (M-2).
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.
Start sha: b7b3a2e896dbcb07d5ac4bacbcea0db9eea09685
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md
index 975cf1180..56238b97a 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md
@@ -1,5 +1,7 @@
 # Conflict Intent (C-initial, Tier 2 only) — resolving text conflicts by stated intent
 
+> With `--worktree <path>` (SKILL.md, section "Worktree binding") every command below runs in `$WT`, the linked worktree where the PR branch is checked out: `git -C "$WT" <args>`, `make -C "$WT" <target>`, and `uv --directory "$WT" <subcommand>` for `uv run`, `uv lock` and `uv lock --check`. The `<python>` call for `lock_trust_findings` is the exception and follows that section. `--worktree "$WT"` is appended to the start of `scripts/collect-conflict-evidence.sh`. Without the option `$WT` is the current folder and nothing below changes.
+
 > **Tier 2 only. Off by default.** This ref applies only when the run was started with `--conflict-max-tier 2`, at `--monitor 3` (L3), inside the Tier 2 merge cycle at `C-initial`. With a cap below 2 (the default is `--conflict-max-tier 0`) or below L3 it is never loaded and no text conflict is ever resolved: Tier 2 is reported, not acted on.
 
 `refs/conflict-mechanical.md` owns the merge cycle (steps 0 to 13). This ref is its Tier 2 part: step 5 (resolve the `text:*` paths) and step 6 (the resolution record and its grounding check), plus the Tier 2 commit message and what follows the merge push. The core decides (`superclaude.pr_submit.conflicts`); this ref guides the judgment.
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
index 164373a8c..5e33fdc37 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
@@ -1,5 +1,7 @@
 # Conflict Mechanical (Wave 0, C-initial, Wave 8a) — detection and the merge cycle
 
+> With `--worktree <path>` (SKILL.md, section "Worktree binding") every command below runs in `$WT`, the linked worktree where the PR branch is checked out: `git -C "$WT" <args>`, `make -C "$WT" <target>`, and `uv --directory "$WT" <subcommand>` for `uv run`, `uv lock` and `uv lock --check`. The `<python>` call for `lock_trust_findings` is the exception and follows that section. `--worktree "$WT"` is appended to each start of `scripts/probe-merge.sh` and `scripts/finish-merge.sh`, and to each start of the evidence script. Without the option `$WT` is the current folder and nothing below changes.
+
 This ref sequences merge-conflict detection and the merge cycle (issue #305). The core (`superclaude.pr_submit.conflicts`, plus `fsm`, `ci`, `run_log` and `recovery`) decides; this ref sequences; the SKILL performs every side effect; each script does bounded I/O and prints exactly one stdout line (a JSON object on success, a `<SCRIPT>_FAIL <reason>` token with exit 2 on failure, details on stderr).
 
 > Every `gh` call below pins the RESOLVED repo (`--repo "$REPO"`, origin's `owner/repo` parsed from `git remote get-url origin`) or a `repos/<owner/repo>/` path. A bare `gh` is a defect. Nothing here ever contacts any repository but `origin`.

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
