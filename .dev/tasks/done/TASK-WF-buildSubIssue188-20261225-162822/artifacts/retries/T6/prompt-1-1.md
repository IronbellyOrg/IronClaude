9bad8ff33c38e05135268ffb8572b1f2b3a95315
Review one task for spec compliance.

Task brief: 
## Task 6: List the specification files that stay out of the commit

Write `.dev/brainstorms/20261225-141602-exp-subtract-first/kept-out-of-git.md`. The specification folder `.dev/brainstorms/20261225-141602-exp-subtract-first/` is committed with this change so that later sub-issues can link to it, except generated records of more than 1,000 lines. Measure every file of the folder; list each file over 1,000 lines with its path, line count and sha256, and say in one sentence why it is left out and how to make it again. Counted on 2026-12-25: `enrichment/case-census.json` (3,022 lines; made by `enrichment/case-census.py`) and `adversarial/adversarial/scoring-record.json` (1,197 lines; made by `adversarial/adversarial/build_scoring_record.py`). The file opens with a section `## In plain words`.

Acceptance criteria:
- `kept-out-of-git.md` names every file of the folder that has more than 1,000 lines, each with a line count and a sha256 that match the file on disk, and names no other file.
- The measured line counts of all files of the folder are saved as `./artifacts/t6-lines.log`.
- No file of the folder is changed other than the new listing file.
Global constraints: 
- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
Start sha: 9bad8ff33c38e05135268ffb8572b1f2b3a95315
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261225-141602-exp-subtract-first/kept-out-of-git.md b/.dev/brainstorms/20261225-141602-exp-subtract-first/kept-out-of-git.md
new file mode 100644
index 000000000..01e39fe34
--- /dev/null
+++ b/.dev/brainstorms/20261225-141602-exp-subtract-first/kept-out-of-git.md
@@ -0,0 +1,19 @@
+# Files of this folder that are kept out of the repository history
+
+## In plain words
+
+Background: this folder holds the specification of the "remove first" experiment (issue 1670). It is committed so that the eight sub-issues can link to it. Two of its files are generated records of more than 1,000 lines; the owner's rule of 2026-12-23 keeps such records out of the history and lists them with their hash instead. They stay on disk in the worktree that made them.
+What each answer does: No answer needed.
+Risks: a reader of the committed folder cannot open the two files. Each can be made again with the script named below; a fresh run may differ from the hash here, because the ledgers and review records it reads keep growing.
+
+## The files left out
+
+Measured on 2026-12-25 over all 29 files of the folder (the full count is in the build package, file `artifacts/t6-lines.log`). Every other file has 617 lines or fewer and is committed.
+
+| File (path inside this folder) | Lines | sha256 |
+|---|---|---|
+| `enrichment/case-census.json` | 3,022 | `a12b90469b84e9c2de431e85eeb0a776f978f06bcffeef2db583e7220b6b682f` |
+| `adversarial/adversarial/scoring-record.json` | 1,197 | `bd7f329a0c96462ba7604fa936c697ebd890b9701698922e68b887a243320e03` |
+
+- `enrichment/case-census.json` is left out because it is a generated count of every past task that reached a third attempt; it is made again by `enrichment/case-census.py`, run from the repository root with the output path as its one argument.
+- `adversarial/adversarial/scoring-record.json` is left out because it is the generated scoring record of the review debate that chose the base draft of the specification; it is made again by `adversarial/adversarial/build_scoring_record.py`.
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t6-lines.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t6-lines.log
new file mode 100644
index 000000000..60a45151d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t6-lines.log
@@ -0,0 +1,30 @@
+    25 ./adversarial/adversarial/base-selection-head.md
+    40 ./adversarial/adversarial/base-selection-tail.md
+   157 ./adversarial/adversarial/base-selection.md
+    87 ./adversarial/adversarial/build_scoring_record.py
+     1 ./adversarial/adversarial/candidate-inputs.json
+   414 ./adversarial/adversarial/debate-transcript.md
+    79 ./adversarial/adversarial/diff-analysis.md
+    51 ./adversarial/adversarial/invariant-probe.md
+    77 ./adversarial/adversarial/merge-log.md
+   522 ./adversarial/adversarial/merged-output.md
+   140 ./adversarial/adversarial/qual-pass-1.json
+   108 ./adversarial/adversarial/qual-pass-2.json
+    33 ./adversarial/adversarial/reconcile.json
+   104 ./adversarial/adversarial/refactor-plan.md
+    24 ./adversarial/adversarial/return-contract.yaml
+    92 ./adversarial/adversarial/scoring-block.md
+  1197 ./adversarial/adversarial/scoring-record.json
+   617 ./adversarial/adversarial/validated-scoring.json
+   252 ./adversarial/adversarial/variant-1-opus-architect.md
+   196 ./adversarial/adversarial/variant-2-sonnet-refactorer.md
+   106 ./adversarial/adversarial/variant-3-haiku-qa.md
+   203 ./design-spec.md
+  3022 ./enrichment/case-census.json
+   135 ./enrichment/case-census.py
+    57 ./enrichment/codebase-context.md
+    19 ./enrichment/snapshot-list.py
+   522 ./merged-requirements.md
+    25 ./return-contract.yaml
+    64 ./seed-brief.md
+  8369 total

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
