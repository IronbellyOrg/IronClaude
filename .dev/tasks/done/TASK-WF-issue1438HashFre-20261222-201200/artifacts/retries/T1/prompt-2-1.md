d6e85a335c8e5fe80c5ac61327e599c1c7c2fad4
Review one task for spec compliance.

Task brief: ## Task 1: Record the scope decisions and the reuse map

Write `./artifacts/design-decisions.md`. It states what "grader" and "judge" mean in this work. The grader is a blind classifier of review claims under a frozen rubric, as `src/superclaude/agents/finding-grader.md` (`model: sonnet`) is used by `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` (`render_batch` line 721, `parse_grader_reply` line 789). The judge is the model that adjudicates between reviewers' outputs: the Decide pair judge in `src/superclaude/cli/review/decide/eval/judge.py` and the merge judge named in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (lines 33 and 666). The family of a model is its entry in the `classes` map of `src/superclaude/cli/review/data/review-tiers.default.json`. Search `src/superclaude/skills/sc-decide-protocol/`, `src/superclaude/commands/decide.md` and `src/superclaude/cli/review/decide/` for the issue's premise that Decide's deep judge and a constant grader both run on Sonnet 5.5, and record what the search finds (the accuracy check of the issue found no such setup).

Acceptance criteria:
T1.AC1: `./artifacts/design-decisions.md` has five headed sections: Meaning of grader and judge, Reuse map, Files that must not change, Allowed files and stop triggers, Unverified premise.
T1.AC2: Files that must not change lists every module path returned by `scorer_closure` in `src/superclaude/cli/review/decide/eval/freeze.py` (the command that produced the list is pasted) plus the six `LAUNCHERS` entries of that file, each as a repo-relative path.
T1.AC3: Reuse map names each symbol imported unchanged, at least `wilson` and `bootstrap` from `src/superclaude/cli/review/decide/eval/stats.py`, `read_calls` from `calls.py`, `Supervisor` and `Unit` from `runner_supervisor.py`, `Deps` from `runner_env.py`, and the served-model capture of `evidence.py`, each with the file and line read.
T1.AC4: Unverified premise records the searched paths and the result of each search, and says the study targets the stop-rule grader and the family rule for any pair.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: d6e85a335c8e5fe80c5ac61327e599c1c7c2fad4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
new file mode 100644
index 000000000..5070a9264
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
@@ -0,0 +1,91 @@
+# Design decisions for issue 1438 (Task 1)
+
+## Meaning of grader and judge
+
+- **Grader.** A blind classifier of review claims under a frozen rubric. It is the role of the `finding-grader` agent (`src/superclaude/agents/finding-grader.md:5` holds `model: sonnet`). The stop-rule script `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` builds its batch prompt with `render_batch` (line 721), reads its reply with `parse_grader_reply` (line 789) and checks the canary answers with `evaluate_reply` (line 819). The grader never sees the spec or the review report, only the numbered claims and the rubric.
+- **Judge.** The model that adjudicates between reviewers' outputs. Two uses exist in the repository:
+  - the Decide pair judge: `src/superclaude/cli/review/decide/eval/judge.py` (prompt builder, reply parser and verdict combination; its answers are `1`, `2`, `equal` or `insufficient_evidence`, lines 29 to 32);
+  - the merge judge of reflect Tier 2: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:33` ("The merge judge is deliberately a different class than every debater") and line 666 ("The protocol does not pin a judge model — sc-adversarial owns that selection").
+- **Family.** The family of a model is its entry in the `classes` map of `src/superclaude/cli/review/data/review-tiers.default.json` (opus, sonnet, haiku, fable, gpt, muse, glm, grok, qwen). A model without an entry has no family and the code that needs a family fails closed.
+- **Family rule.** A grader and the judge it serves never share a family. The rule is written for any grader and judge pair; the study measures one grading task (the stop-rule claim grader).
+
+## Reuse map
+
+Imported unchanged from the Decide evaluation package (read-only; the study adds new code and never edits these files):
+
+| Symbol | File and line read | Use in this study |
+|---|---|---|
+| `wilson(k, n)` | `src/superclaude/cli/review/decide/eval/stats.py:24` | 95 percent interval of every rate |
+| `bootstrap(cases, fn, seed, n)` | `src/superclaude/cli/review/decide/eval/stats.py:119` | seeded bootstrap difference to Opus |
+| `read_calls(models_path)` | `src/superclaude/cli/review/decide/eval/calls.py:170` | reads the `seconds`, `tokens_in`, `tokens_out` fields of call rows |
+| `Unit` | `src/superclaude/cli/review/decide/eval/runner_supervisor.py:152` | one model call and its folders (judge layout: `base` is the one folder, completion record `verdict.json`) |
+| `Supervisor` | `src/superclaude/cli/review/decide/eval/runner_supervisor.py:200` | runs the units with retries and resume |
+| `Deps` | `src/superclaude/cli/review/decide/eval/runner_env.py:128` | everything a test replaces (process class, proxy, evidence capture, clock) |
+| `gateway_alias(model, support_dir)` | `src/superclaude/cli/review/decide/eval/evidence.py:81` | launch id of a gateway model |
+| served-model capture: `(served_model, proof, status)` | `src/superclaude/cli/review/decide/eval/evidence.py:236` to `252`, `call_evidence_group` at line 255 | `status` is `served`, `substituted`, `unknown` or `unserved`; anything but `served` makes the call INVALID in this study |
+| `sha256_json` | `src/superclaude/cli/review/panel.py` (named in Task 6) | root hash of the freeze |
+
+Also reused, outside the decide package: `render_batch`, `parse_grader_reply` and `evaluate_reply` of `stoprule.py` (lines 721, 789, 819) and the panel `resolve`, `hard_exclude` and `strict_distinct` of `src/superclaude/cli/review/panel.py` (Task 14).
+
+## Files that must not change
+
+Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs`, `src/superclaude/cli/review/decide/eval/runner.py:172`). No file below is edited by this work.
+
+Command that produced both lists (run from the repository root; it prints the values of `scorer_closure(PACKAGE_ROOT)` from `src/superclaude/cli/review/decide/eval/freeze.py:509` and then the paths of `LAUNCHERS`, each as a repo-relative path, nine module lines first and six launcher lines after them):
+
+```
+uv run python -I -c "from superclaude.cli.review.decide.eval.freeze import scorer_closure, LAUNCHERS, PACKAGE_ROOT; root = PACKAGE_ROOT.parent.parent; [print(p.relative_to(root)) for p in sorted(scorer_closure(PACKAGE_ROOT).values())]; [print((PACKAGE_ROOT / rel).relative_to(root)) for _, rel in LAUNCHERS]"
+```
+
+Modules returned by `scorer_closure` (9; the roots are `score`, `judge`, `cases`, `calls`, `stats`, `leak` of `SCORER_ROOTS`, freeze.py:63, plus the decide modules they import):
+
+- `src/superclaude/cli/review/decide/contract.py`
+- `src/superclaude/cli/review/decide/eval/_proc.py`
+- `src/superclaude/cli/review/decide/eval/calls.py`
+- `src/superclaude/cli/review/decide/eval/cases.py`
+- `src/superclaude/cli/review/decide/eval/harvest.py`
+- `src/superclaude/cli/review/decide/eval/judge.py`
+- `src/superclaude/cli/review/decide/eval/leak.py`
+- `src/superclaude/cli/review/decide/eval/score.py`
+- `src/superclaude/cli/review/decide/eval/stats.py`
+
+The six `LAUNCHERS` entries (freeze.py:69 to 76):
+
+- `src/superclaude/cli/review/decide/eval/runner.py`
+- `src/superclaude/cli/review/decide/eval/evidence.py`
+- `src/superclaude/cli/pipeline/process.py`
+- `src/superclaude/cli/review/decide/eval/runner_env.py`
+- `src/superclaude/cli/review/decide/eval/runner_supervisor.py`
+- `src/superclaude/cli/review/decide/eval/runner_judge.py`
+
+Also not changed: `src/superclaude/cli/review/data/review-tiers.default.json`, and the output of `superclaude review panel resolve` (the golden tests pin it).
+
+## Allowed files and stop triggers
+
+Allowed to create or edit: `src/superclaude/cli/review/` (new modules `grader.py`, `grader_select.py`, `grader_eval/`, `grader_eval_cmd.py`, `panel_cmd.py` additions, the `__init__.py` module list, new data files) and `tests/review/` (evaluation assets under `tests/review/grader_eval/`). Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed.
+
+Not allowed, listed as follow-ups in the comparison report: the skill text of reflect, workflow and the stop-rule skill, `finding-grader.md`, `pyproject.toml`, and any GitHub write.
+
+Stop triggers:
+
+- Task 8 needs the owner's own words (threshold margin, repeat counts, case and arm counts); without that record nothing downstream runs.
+- Task 9 stops before the freeze when Opus cannot be served, when no larger or no smaller model can be served, or when no live call can be made.
+- Task 10 stops when the usable-reference rule gives "reference unavailable".
+- Task 16 ships nothing when fewer than two allowed larger families have passing shippable arms.
+- Between Task 9 and Task 13 no hashed file is edited and no integration branch is merged.
+- Paid live calls (Tasks 9 to 12) are run by the coordinator, not by this worker (coordinator instruction of 2026-12-22, message `msg_fd79f8ed49a7`); each call goes through its own proxy with its own proxy log, reusing `src/superclaude/cli/review/decide/eval/proxy.py`, and the Opus reference counts only when the isolated log shows Opus answered every reply.
+
+## Unverified premise
+
+The issue's premise is that Decide's deep judge and a constant grader both run on Sonnet 5.5. The searches found no such setup:
+
+| Searched path | Pattern | Result |
+|---|---|---|
+| `src/superclaude/skills/sc-decide-protocol/` | `sonnet`, `judge`, `grader`, `deep`, `opus`, `5.5` (case-insensitive) | no match |
+| `src/superclaude/commands/decide.md` | `sonnet`, `deep judge`, `constant grader`, `grader`, `judge`, `opus`, `tier`, `deep`, `5.5` | no match |
+| `src/superclaude/commands/decide.md` | `model` (case-insensitive, no word boundary) | one match, `decide.md:3`: the file name `models.jsonl` in the description line, not a judge or grader setup |
+| `src/superclaude/cli/review/decide/` (all `.py`) | `sonnet` | two matches, neither a judge or grader setup: `eval/harvest.py:214` (a topic regex) and `eval/runner_env.py:45` (the `ANTHROPIC_DEFAULT_SONNET_MODEL` environment variable name) |
+| `src/superclaude/cli/review/decide/eval/` | `grader` | no match |
+| `src/superclaude/agents/finding-grader.md` | `^model:` | `model: sonnet` (line 5): the one grader that names Sonnet |
+
+Result: the premise is not confirmed. The study therefore targets the stop-rule claim grader (the one grading task with a named grader agent, a frozen rubric and canaries) and the family rule for any grader and judge pair.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
index 433971d86..5070a9264 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
@@ -31,12 +31,10 @@ Also reused, outside the decide package: `render_batch`, `parse_grader_reply` an
 
 Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs`, `src/superclaude/cli/review/decide/eval/runner.py:172`). No file below is edited by this work.
 
-Command that produced the first list (run from the repository root with `uv run python -I`; it prints the keys of `scorer_closure(PACKAGE_ROOT)` from `src/superclaude/cli/review/decide/eval/freeze.py:509` as repo-relative paths):
+Command that produced both lists (run from the repository root; it prints the values of `scorer_closure(PACKAGE_ROOT)` from `src/superclaude/cli/review/decide/eval/freeze.py:509` and then the paths of `LAUNCHERS`, each as a repo-relative path, nine module lines first and six launcher lines after them):
 
 ```
-from superclaude.cli.review.decide.eval.freeze import scorer_closure, LAUNCHERS, PACKAGE_ROOT
-closure = scorer_closure(PACKAGE_ROOT)
-launchers = [(n, PACKAGE_ROOT / rel) for n, rel in LAUNCHERS]
+uv run python -I -c "from superclaude.cli.review.decide.eval.freeze import scorer_closure, LAUNCHERS, PACKAGE_ROOT; root = PACKAGE_ROOT.parent.parent; [print(p.relative_to(root)) for p in sorted(scorer_closure(PACKAGE_ROOT).values())]; [print((PACKAGE_ROOT / rel).relative_to(root)) for _, rel in LAUNCHERS]"
 ```
 
 Modules returned by `scorer_closure` (9; the roots are `score`, `judge`, `cases`, `calls`, `stats`, `leak` of `SCORER_ROOTS`, freeze.py:63, plus the decide modules they import):
@@ -84,7 +82,8 @@ The issue's premise is that Decide's deep judge and a constant grader both run o
 | Searched path | Pattern | Result |
 |---|---|---|
 | `src/superclaude/skills/sc-decide-protocol/` | `sonnet`, `judge`, `grader`, `deep`, `opus`, `5.5` (case-insensitive) | no match |
-| `src/superclaude/commands/decide.md` | `sonnet`, `deep judge`, `constant grader`, `grader`, `judge`, `model`, `opus`, `tier`, `deep`, `5.5` | no match |
+| `src/superclaude/commands/decide.md` | `sonnet`, `deep judge`, `constant grader`, `grader`, `judge`, `opus`, `tier`, `deep`, `5.5` | no match |
+| `src/superclaude/commands/decide.md` | `model` (case-insensitive, no word boundary) | one match, `decide.md:3`: the file name `models.jsonl` in the description line, not a judge or grader setup |
 | `src/superclaude/cli/review/decide/` (all `.py`) | `sonnet` | two matches, neither a judge or grader setup: `eval/harvest.py:214` (a topic regex) and `eval/runner_env.py:45` (the `ANTHROPIC_DEFAULT_SONNET_MODEL` environment variable name) |
 | `src/superclaude/cli/review/decide/eval/` | `grader` | no match |
 | `src/superclaude/agents/finding-grader.md` | `^model:` | `model: sonnet` (line 5): the one grader that names Sonnet |

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md:34 anchor="the command that produced the list is pasted" chk=y,y,n,n family=recipe-not-runnable fix=replace the fragment with a runnable command that prints the repo-relative paths first=A1 origin=new: the pasted command is three assignment lines with no print, so run as written it outputs nothing, and the prose says it prints keys that are dotted names
F1.2 sev=blocking trigger=B2 ac=T1.AC4 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md:87 anchor=src/superclaude/commands/decide.md:3 chk=n,y,n,n family=search-result-misrecorded fix=record one match for the pattern model at decide.md:3 first=A1 origin=new: the decide.md row says the pattern model gives no match, but line 3 contains models.jsonl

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
