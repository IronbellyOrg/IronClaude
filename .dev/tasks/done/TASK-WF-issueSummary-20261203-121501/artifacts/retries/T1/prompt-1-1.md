04a105de175a977dfed469c4e79a1e8a70bc6752
Review one task for spec compliance.

Task brief: ## Task 1: Write the Wave 9 ref

Rewrite `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` (at most 60 lines). Keep the first line `# Wave 9: Return contract` and the line `Template: templates/entry.md`; drop the "Scaffolding" declaration and keep naming issue 716 and now also issue 784 as owners. State: the work report entry is written first (existing Wave 9 behavior), then one result block is printed last, once per issue's workflow, also when the session stops early. Give one fenced yaml block with the single root key `coordinator_return:` and exactly these keys: `issue` (number), `pr` (number or null), `outcome` (`complete | partial | stopped`), `escalations` (list of one-sentence strings, each naming what waits on a person and the one next step, as the closeout `escalations` list in `docs/designs/sc-closeout.md` section 3.3), `stop` (STOP code or null). Give the `outcome` mapping: `complete` when the issue's workflow settled; `partial` when the closeout hand-back is "not done" (issue 771) or a worker is not settled (issue 800); `stopped` when the session stopped early, with `stop` then set. State that `round` and `Run id` are added only when issues 799 and 786 land, and that the block is separate from the FR-26 JSON verb contract and from the worker-side contract of issue 954.

Acceptance criteria:
- The ref's yaml block parses with `yaml.safe_load` into a mapping with the single key `coordinator_return` holding exactly the five keys, and contains no `round`, `run_id`, `verdict`, `merge_commit`, `audit`, `entry` or `task` key.
- The ref names the three outcome words and the early-stop rule (block still printed, `outcome: stopped`, `stop` set).

Global constraints: - This branch is stacked on the branch of pull request 1124 (issue 782), which already holds the coordinator skill layout: Wave 9 is a row of the wave table in `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its ref `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` is a scaffold. Edit that ref and that row; add no second final wave and no new template file.
- The 782 layout test `tests/skills/test_coordinator_protocol.py` binds the layout: every template is named by a wave and listed in `WRITING_WAVES`, a scaffold ref is at most 25 lines and says "Scaffolding", a built ref is at most 60 lines (`BUILT_WAVES`, `MAX_BUILT_REF_LINES`), each ref names an owning issue (`issue NNN`), carries a `Template:` line equal to its wave-table cell, and uses no dash characters (en or em), no git or gh write verb, no `src/superclaude/` path and no `E-` token missing from the SKILL.md error table. Keep every one of those rules.
- The block is a separate coordinator block in the closeout style (`src/superclaude/skills/sc-closeout-protocol/templates/result.md`). It is not the FR-26 JSON verb schema and not a copy of the closeout fields (no verdict, merge_commit, audit, entry or task keys).
- Do not add a `round` field (waits for issue 799) or a `Run id` field (waits for issue 786).
- The stop code is the one issue 783 defines; until it lands, name the codes already in the SKILL.md error table (`E-COORD-NO-GUIDE`, `E-COORD-NOT-A-PERSON-SESSION`, `E-COORD-REF-MISSING`, `E-COORD-TEMPLATE-MISSING`) and say the list is provisional.
- Edit only `src/superclaude/` and `tests/`. Run `make sync-dev` and stage the `src/` side only, never anything under `.claude/`. Installed primitives never name `src/superclaude/...` paths; use `~/.claude/skills/sc-coordinator-protocol/...` in skill text.
Start sha: 04a105de175a977dfed469c4e79a1e8a70bc6752
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md b/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md
index cf6541e3b..1130db66e 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md
@@ -1,8 +1,33 @@
 # Wave 9: Return contract
 
-Scaffolding: this file is a placeholder. The wave body is owned by issue 716 (its closing review).
+The result block is built by issue 784 (item C3 of issue 716). The work report entry file is still owned by issue 716 and its verb is not built yet.
 
-Purpose: write the work report entry and print one machine-readable result last, also after a stop.
+Purpose: write the work report entry, then print one result block last, also after a stop.
 Commands: `superclaude coordinator report-entry` (SPEC FR-26; verb not built yet).
 Template: `templates/entry.md`
 Ends when: the entry file is complete and one result is printed that says what was done, what is left and what waits on a person.
+
+## The result block
+
+Print it once for each issue's workflow, as the last thing the session prints, when the workflow ends and also when the session stops early. It is a separate coordinator block in the style of the `/sc:closeout` result. It is not the JSON of the FR-26 verbs and not a copy of the closeout fields. Print exactly these five keys under one root key and add none:
+
+```yaml
+coordinator_return:
+  issue: <number>
+  pr: <number or null>
+  outcome: complete | partial | stopped
+  escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
+  stop: <STOP code or null>
+```
+
+## Fields
+
+- `outcome: complete`: the issue's workflow settled and nothing waits on a person. `escalations` is `[]` and `stop` is `null`.
+- `outcome: partial`: work is left. The closeout hand-back of work that is not done (issue 771) feeds this value, and so does a worker that is not settled (issue 800). Every item that waits on a person has one sentence in `escalations`.
+- `outcome: stopped`: the session stopped early. The block is still printed, `stop` holds the STOP code that fired and `escalations` says what a person must do. Until issue 783 defines the stop codes, `stop` is one of the codes in the error table of `SKILL.md`.
+- `pr`: the pull request number, or `null` when none was opened.
+- `escalations`: written as the `escalations` list of the `/sc:closeout` result (section 3.3 of `docs/designs/sc-closeout.md`). A person answers in chat, by a dashboard response or through the coordinator relay.
+
+## Not in the block yet
+
+The `round` field waits for issue 799 (hand-back rounds) and the Run id field waits for issue 786 (Run lifecycle). Do not add either one before those issues land. The contract each worker keeps of its own (issue 954) is a different record and is not defined here.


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
