aadb6cac099df3df4cbb8e1d57ae4455d3d5c1a1
Review one task for spec compliance.

Task brief: ## Task 6: Update the flags guide option row

Depends on: Task 1

In `docs/user-guide/flags.md` change the `--max-rounds` row (line 182) from "Number (default `2`, hard cap `5`)" to "Number (default `4`, hard cap `6`)". Read the paragraph on line 187 and keep it unchanged unless it names the old default or cap: its statements that Tier 2 conflict resolution needs "at least two remaining rounds" and that `--max-rounds 1` cannot fund Tier 2 resolution remain true and are about explicit budgets.

Acceptance criteria (ids in source order):
- T6.AC1: The row at the `--max-rounds` entry of `docs/user-guide/flags.md` reads default `4` and hard cap `6`, and no other line of the file names a default of 2 or a cap of 5 for `--max-rounds`.
- T6.AC2: The monitor default (`3`) and the conflict cap default (`0`) sentences on line 187 are unchanged.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: aadb6cac099df3df4cbb8e1d57ae4455d3d5c1a1
Diff against the start snapshot: diff --git a/docs/user-guide/flags.md b/docs/user-guide/flags.md
index 93dd9221c..ab7b89fe5 100644
--- a/docs/user-guide/flags.md
+++ b/docs/user-guide/flags.md
@@ -179,7 +179,7 @@ Operations: `status`, `add <path>...`, `commit [<path>...]`, `branch [list | cre
 | `--monitor` | Autonomy ceiling | `0` (open the PR only), `1`, `2`, `3` (default `3`) |
 | `--pr` | Attach to an existing PR instead of opening one | PR number |
 | `--resume` | Rebuild state from a run log | Path to `monitor-run-<N>.jsonl` |
-| `--max-rounds` | Remediation cycles | Number (default `2`, hard cap `5`) |
+| `--max-rounds` | Remediation cycles | Number (default `4`, hard cap `6`) |
 | `--conflict-max-tier` | Highest merge-conflict tier permitted, subject to the monitor ceiling | `0` (default: detect and report only), `1` (also root `uv.lock` regeneration, opt-in), `2` (also initial intent-based text/tree resolution at monitor `3`) |
 | `--merge-guard` | Hold the PR as a draft while a fix cycle runs, at monitor `3` only | `draft` (default), `off` |
 | `--head` / `--base` / `--title` / `--body` | PR details | Branch names, text |


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited file is Markdown (not indexed). The orchestrator Grepped the file: the only other round-related text is line 187 (Tier 2 needs at least two remaining rounds; --max-rounds 1 cannot fund Tier 2), which is unchanged. Constants it must agree with: src/superclaude/pr_submit/fsm.py:32-33.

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
