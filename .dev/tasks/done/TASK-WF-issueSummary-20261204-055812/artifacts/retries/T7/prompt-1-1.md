d06b57ccf5a7dbea966d963fb70f178e62adc268
Review one task for spec compliance.

Task brief: T7 (Task 7: Update the cap-edits table and its byte copy)

The severity-rule fixture `tests/skills/fixtures/review_severity_cap_edits.yaml` must stay a byte copy of `.dev/review-severity-rule/cap-edits.yaml` (`test_ej_fixtures_are_byte_copies_of_the_plan_tables`). In both files, in the `handled_elsewhere` list (lines 449 and 452): change the site text at line 449 so it says the same line now sits in rf-qa and rf-qa-qualitative, and delete the whole `src/superclaude/agents/rf-analyst.md:74` row (lines 452 to 454) because that file no longer exists. Make the identical edit in both files.

Acceptance criteria: (AC ids below are T7.AC1, T7.AC2, ... in order)
- [T7.AC1] `cmp tests/skills/fixtures/review_severity_cap_edits.yaml .dev/review-severity-rule/cap-edits.yaml` reports no difference.
- [T7.AC2] `uv run pytest tests/skills/test_review_severity_rule.py -q` passes, and `git grep -n -w rf-analyst -- tests/skills .dev/review-severity-rule/cap-edits.yaml` prints nothing.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: d06b57ccf5a7dbea966d963fb70f178e62adc268
Diff against the start snapshot: 
diff --git a/.dev/review-severity-rule/cap-edits.yaml b/.dev/review-severity-rule/cap-edits.yaml
index 9688637b4..52b347043 100644
--- a/.dev/review-severity-rule/cap-edits.yaml
+++ b/.dev/review-severity-rule/cap-edits.yaml
@@ -446,12 +446,9 @@ rows:
 handled_elsewhere:
   - site: "src/superclaude/skills/sc-implement-protocol/refs/{retry,qa,ledger}.md and plugins/superclaude/skills/sc-implement-protocol/refs/{retry,qa,ledger}.md"
     reason: "/sc:implement keeps its own severity model and ladder; option A (remove the second A2 repair) is a separate task (inventory section 4 item 2), with its tests test_implement_severity_static.py, test_implement_severity_replay.py, test_task_workspace_lifecycle.py"
-  - site: "the Fix Cycles rule line of the removed team-lead agent (line 462 at the time; since the issue 572 cleanup the same line sits in rf-analyst, rf-qa and rf-qa-qualitative)"
+  - site: "the Fix Cycles rule line of the removed team-lead agent (line 462 at the time; since the issue 572 cleanup the same line sits in rf-qa and rf-qa-qualitative)"
     text: "(max 3 cycles per phase). If max cycles exhausted, HALT and ask user"
     reason: "changes the sha256 pinned by tests/audit/test_dnsp_all_agents_fail_bypass.py and tests/audit/fixtures/fix-cycles-rule.txt; edited together with the DNSP lines below"
-  - site: "src/superclaude/agents/rf-analyst.md:74"
-    text: "(max-3-cycles HALT-and-ask-user contract); sha256 frozen at `51725c0f…`"
-    reason: "DNSP clause: 'max-3-cycles' token and sha re-pin"
   - site: "src/superclaude/agents/rf-qa.md:82"
     text: "same DNSP clause ('max-3-cycles', sha256 51725c0f…)"
     reason: "DNSP clause: token and sha re-pin"
diff --git a/tests/skills/fixtures/review_severity_cap_edits.yaml b/tests/skills/fixtures/review_severity_cap_edits.yaml
index 9688637b4..52b347043 100644
--- a/tests/skills/fixtures/review_severity_cap_edits.yaml
+++ b/tests/skills/fixtures/review_severity_cap_edits.yaml
@@ -446,12 +446,9 @@ rows:
 handled_elsewhere:
   - site: "src/superclaude/skills/sc-implement-protocol/refs/{retry,qa,ledger}.md and plugins/superclaude/skills/sc-implement-protocol/refs/{retry,qa,ledger}.md"
     reason: "/sc:implement keeps its own severity model and ladder; option A (remove the second A2 repair) is a separate task (inventory section 4 item 2), with its tests test_implement_severity_static.py, test_implement_severity_replay.py, test_task_workspace_lifecycle.py"
-  - site: "the Fix Cycles rule line of the removed team-lead agent (line 462 at the time; since the issue 572 cleanup the same line sits in rf-analyst, rf-qa and rf-qa-qualitative)"
+  - site: "the Fix Cycles rule line of the removed team-lead agent (line 462 at the time; since the issue 572 cleanup the same line sits in rf-qa and rf-qa-qualitative)"
     text: "(max 3 cycles per phase). If max cycles exhausted, HALT and ask user"
     reason: "changes the sha256 pinned by tests/audit/test_dnsp_all_agents_fail_bypass.py and tests/audit/fixtures/fix-cycles-rule.txt; edited together with the DNSP lines below"
-  - site: "src/superclaude/agents/rf-analyst.md:74"
-    text: "(max-3-cycles HALT-and-ask-user contract); sha256 frozen at `51725c0f…`"
-    reason: "DNSP clause: 'max-3-cycles' token and sha re-pin"
   - site: "src/superclaude/agents/rf-qa.md:82"
     text: "same DNSP clause ('max-3-cycles', sha256 51725c0f…)"
     reason: "DNSP clause: token and sha re-pin"

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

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
