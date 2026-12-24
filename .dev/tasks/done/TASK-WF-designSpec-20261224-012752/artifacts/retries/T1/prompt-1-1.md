48cb82e1ac94d42c660105513b61e26239c8bb9a
Review one task for spec compliance.

Task brief: ## Task 1: Write the handover notes

Write `./artifacts/handoff-notes.md` for the coordinator, from `./source.md` sections 1, 10 and 11 and from `merged-requirements.md` in `.dev/brainstorms/20261223-185220-tier-slot-aliases/` (sections 1, 3, 7 and 8). The notes post nothing and change nothing outside `./artifacts/`. This task does not wait for the build gate.

Covers: REQ-1716001, REQ-1716004, REQ-1716006, REQ-1716007

Acceptance criteria:
- T1.AC1: The notes name the file where the brainstorm compares at least ways (a), (b) and (c), and give the two forms the owner picked, in the owner's recorded words; they say the family form is another form than a slot name and that the owner decided it.
- T1.AC2: They say whether issue 1282 should be merged into this issue (yes), that it is closed only on the owner's word, and that its leftover profile work goes to issue 1455.
- T1.AC3: For issue 1402 they say: the study keeps the exact model name while it measures; its shipped Haiku agent changes to `claude-gw-current-claude-haiku` before its pull request merges; it takes integration before its new lock and not again until its study has ended; it still owes the roles-file names, a fresh route proof and three live calls.
- T1.AC4: They say this issue is not closed until the implementation issue is filed and the block on issue 1402 has moved to it, and that the release note must say to install with `--force` and to reopen sessions.
- T1.AC5: They give the rollback order of section 11: first put the exact model name back in issue 1402's agent file and roles file, then revert this change.
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: 48cb82e1ac94d42c660105513b61e26239c8bb9a
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/handoff-notes.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/handoff-notes.md
new file mode 100644
index 000000000..395692382
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/handoff-notes.md
@@ -0,0 +1,30 @@
+# Handover notes for the coordinator, issue 1716
+
+## Where the ways were compared
+
+`.dev/brainstorms/20261223-185220-tier-slot-aliases/merged-requirements.md`, section 3, compares ways (a), (b), (c) and others.
+
+The owner picked two forms, chat 2026-12-24, verbatim (relayed by the coordinator): "let's go with just the family name then.  I would also like to allow the tier and model syntax as well. there are use cases where we want to specific model that evals better and then there are other cases where we just want the second best tier three model for example and if we change that from one model to the other based on the benchmarks that's fine"
+
+The two forms are the family name (`claude-gw-current-claude-haiku`) and the bare slot (`claude-gw-t3model02`). The family name is another form than a slot name, and the owner decided it.
+
+## Issue 1282 (a "latest" alias)
+
+It should be merged into issue 1716: yes. It is closed only on the owner's word. Its leftover profile work goes to issue 1455.
+
+## Issue 1402 (the handoff command and its model study)
+
+- The study keeps the exact model name while it measures.
+- Its shipped Haiku agent changes to `claude-gw-current-claude-haiku` before its pull request merges.
+- It takes integration before its new lock and not again until its study has ended.
+- It still owes the names in its roles file, a fresh route proof and three live calls.
+
+## Closing and release
+
+- Issue 1716 is not closed until the implementation issue is filed and the block on issue 1402 has moved to it.
+- The release note must say to install with `--force` and to reopen sessions.
+- The change is not installed on this machine (`superclaude install`) before the last stage of the issue 1402 study.
+
+## Rollback order
+
+First put the exact model name back in issue 1402's agent file and roles file, then revert this change.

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
