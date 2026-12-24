03d2d3b287a99b02117727285ec822924b121a87
Review one task for spec compliance.

Task brief: ## Task 9: Run the preflight and freeze scorers, arms and cases

Depends on: Task 8

Run `uv run superclaude review grader-eval preflight`: one tiny unscored call per model in `arms.json` with its frozen accepted effort, recording the requested and the served model in `./artifacts/preflight.md`. Stop before the freeze, record the reason in `./artifacts/preflight.md` and ask the coordinator, when claude-opus-5-5 cannot be served, when no larger model can be served, when no smaller model can be served, or when no live call can be made at all (gateway or `claude` command unavailable). An effort refusal is reported separately from an unservable model; a retry at another effort is allowed before the freeze only with a verified value. Any other model that cannot be served is removed from `arms.json` together with every arm that seats it; the pruned list, the reason and the new call counts go to `./artifacts/preflight.md`, and the run stops for the owner's confirmation of the pruned matrix before the freeze. Then run the format check `scripts/ruff.sh format --check` on the new mutable Python files only (the frozen decide modules are excluded by the existing project configuration and are checked by hash and an empty diff instead; the formatter configuration is not changed), run `uv run superclaude review grader-eval freeze`, and `uv run superclaude review grader-eval verify`.

Covers: REQ-1438001

Acceptance criteria:
T9.AC1: `./artifacts/preflight.md` lists every model with requested and served identity and effort, every excluded model with its reason, and any pruned arms with the new counts; `tests/review/grader_eval/arms.json` holds only served models, still holds the Opus arm, and still holds at least one larger and one smaller model.
T9.AC2: Tests with the fakes cover the three stop cases (no Opus, no larger model, no smaller model) while other models stay available.
T9.AC3: `tests/review/grader_eval/freeze.json` exists with the cases, scorers and arms groups, the environment group, the study id, `frozen_at` and the root hash, and `uv run superclaude review grader-eval verify` exits 0; the format check passes on the new mutable files and `git status` shows no change to a frozen decide module.
T9.AC4: `tests/review/grader_eval/results.jsonl` holds no scored row at this point.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 03d2d3b287a99b02117727285ec822924b121a87
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/preflight.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/preflight.md
new file mode 100644
index 000000000..4799e3a0d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/preflight.md
@@ -0,0 +1,29 @@
+| Model requested | Model served | Effort | Result | Reasons |
+|---|---|---|---|---|
+| claude-opus-5-6 | claude-opus-5-6 | high | served | - |
+| claude-sonnet-5-6 | claude-sonnet-5-6 | high | served | - |
+| gpt-6.1-sol | gpt-6.1-sol | high | served | - |
+| muse-wonder-full-1.0 | muse-wonder-full-1.0 | high | served | - |
+| glm-5.4 | glm-5.4 | high | served | - |
+| grok-4.7 | grok-4.7-build | high | served | - |
+| qwen4-max | qwen4-max | high | served | - |
+| muse-wonder-1.0 | muse-wonder-1.0 | high | served | - |
+| muse-spark-1.3 | muse-spark-1.3 | high | served | - |
+| gpt-6.1-terra | gpt-6.1-terra | high | served | - |
+| gpt-6-luna | gpt-6-luna | high | served | - |
+| muse-ember-1.1 | muse-ember-1.1 | high | served | - |
+| claude-haiku-5-5 | claude-haiku-5-5 | high | served | - |
+
+## Study 2 (`grader-eval-1438-2`): the matrix that was frozen
+
+The table above is the passing preflight of study 1 (13 models). Study 2 uses the same runner and the 12 rows above without `glm-5.4`; no new preflight was run.
+
+Excluded model: `glm-5.4`. Reason: the owner said on 2026-12-23 in chat, relayed by the coordinator, "remove glm 5.4 from all testing." It was served in the preflight, so it is not removed for being unservable.
+
+Pruned arms: 20 arms seated `glm-5.4` (1 with one seat, 9 with two, 10 with three). New counts: 12 models, 54 arms (1 gold, 3 larger, 50 smaller). Scored calls: gold 30, larger models 90, smaller models 480, together 600.
+
+The plan asks for the owner's confirmation of a pruned matrix before the freeze. Here the owner's own order removed the model, and the coordinator ordered a new study id and freeze without a further question (message of 2026-12-23).
+
+## The three stop cases
+
+The preflight command does not stop by itself: it prints which models were served, and the person or agent running it stops on that table. The test `test_preflight_shows_each_stop_case_while_other_models_stay_served` in `tests/review/test_grader_evaluation.py` covers the three cases (Opus down, no larger model, no smaller model) with fakes. Only the missing Opus case is also refused by code, because the arms file then has no gold arm. The test run is in `t9-stop-cases-test.log`.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log
new file mode 100644
index 000000000..ee2bc70f3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log
@@ -0,0 +1,21 @@
+== verify
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+exit=0
+== verify --ci
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+exit=0
+== format check on the new mutable Python files
+11 files already formatted
+exit=0
+== git status of the decide modules (no line means unchanged)
+exit=0
+== score twice
+ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1  tests/review/grader_eval/studies/grader-eval-1438-2/scores.json
+exit=0
+ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1  tests/review/grader_eval/studies/grader-eval-1438-2/scores.json
+== rows by stage and first start
+600 {('gold', 'valid'): 30, ('h1', 'valid'): 89, ('h1', 'INVALID'): 1, ('h2', 'valid'): 462, ('h2', 'INVALID'): 18}
+frozen_at 2026-12-23T18:10:56Z first 2026-12-23T18:10:57Z
+valid rows missing requested/served/seconds/tokens 0
+invalid rows missing requested/status/rule 0
+rows with another freeze root 0
diff --git a/tests/review/grader_eval/record-grader-eval-1438-1/departures.md b/tests/review/grader_eval/record-grader-eval-1438-1/departures.md
new file mode 100644
index 000000000..91cb1acf5
--- /dev/null
+++ b/tests/review/grader_eval/record-grader-eval-1438-1/departures.md
@@ -0,0 +1,23 @@
+# Study grader-eval-1438-1: why it stopped
+
+## Stopped on 2026-12-23 at 17:57 UTC, during stage h2
+
+The owner said in chat on 2026-12-23: "remove glm 5.4 from all testing." (relayed by the coordinator COORD-IronClaude). The coordinator stopped the h2 stage. Taking `glm-5.4` out changes the arms, so the study cannot continue under its freeze: a new study id (`grader-eval-1438-2`) and a new freeze replace it, and gold and h1 run again. No row of this study counts in the new one.
+
+## State when stopped
+
+- Frozen root: `d24cf790a103ab46ea73fc31db49bef7dab27bae66a6383c006ebcf15565202a` (`../freeze.json`); `grader-eval verify` passed on it just before the files below changed.
+- `../results.jsonl`: 120 rows (30 gold, 90 h1). Stage h2 wrote no row.
+- h2 had run `glm-5.4` calls only: 33 finished calls, 32 with a reply that passed the check and 1 rejected (batch B1, repeat 4: "not a JSON line"); 43 attempt records, 10 of them at the 600 s limit, 355 s on average. Over the first 40 attempts (to 17:41): 338 s on average, 8 at the limit.
+- The call files are under `.dev/evals/grader-eval-1438/grader-eval-1438-1/`, which is not committed.
+
+## The record
+
+`../freeze.json` and `../results.jsonl` are left as they were. The frozen files that changed afterwards are copied here as they were frozen:
+
+| Copy | File it was |
+|---|---|
+| `arms.json` | `tests/review/grader_eval/arms.json` |
+| `analysis-plan.md` | `tests/review/grader_eval/analysis-plan.md` |
+| `arms.py.txt` | `src/superclaude/cli/review/grader_eval/arms.py` |
+| `freeze.py.txt` | `src/superclaude/cli/review/grader_eval/freeze.py` |
diff --git a/tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json b/tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json
new file mode 100644
index 000000000..192b1e495
--- /dev/null
+++ b/tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json
@@ -0,0 +1,46 @@
+{
+  "schema": "grader-eval-freeze/1",
+  "study_id": "grader-eval-1438-2",
+  "frozen_at": "2026-12-23T18:10:56Z",
+  "root": "8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2",
+  "cases": {
+    "tests/review/grader_eval/cases.json": "4c14bc60d905665aed078b2b822217403a976ce6b5b5c8af4f437c154abe1329",
+    "prompt:B1": "c5dbf06910c3972ddcc6668d0c2098c2cdc6cd58728ee4bdede1541d068b1d1d",
+    "prompt:B2": "549e60e91a73657028ac796adfab994119769346e829710eb538e657e3d39d41",
+    "prompt:B3": "e260bc87f5fd0006e5eec387e33cffbb3b289e7a57268324edaba17848399216",
+    "prompt:B4": "635c69c5d19265db42c8c2ed420a7f399e80c42841a59ad3a3b6505003cb07ac",
+    "prompt:B5": "79094db69351e86c20e1182c427ea5d2228a4d2a72df3295bc353e264cb9c5a6",
+    "prompt:B6": "8e70a6470d2e9418cf991b2f154350b3e99e03a2585661a16f4cdfcb2a9447a6"
+  },
+  "scorers": {
+    "src/superclaude/cli/review/decide/eval/calls.py": "9d0f21ba07ec04677a81b8e90cc60bb84c0d3fd74a19d641a160e52aac62af4f",
+    "src/superclaude/cli/review/decide/eval/evidence.py": "a2aaef9ead319e5eed974559783b940a3e2c7a7c406ddaa384f76e4d224d4ab1",
+    "src/superclaude/cli/review/decide/eval/runner_supervisor.py": "f524bf084c75af954fb42592c2b8a82c60a3132b3e76b8c8ba680e4a3d7d78c5",
+    "src/superclaude/cli/review/decide/eval/stats.py": "169ac0fd47dee251c34a4bf9be974d132923016208c4e83e13d19e476a0ceb8b",
+    "src/superclaude/cli/review/grader.py": "4f0240cd51f4aa79d5403867acfbd9e43f3cfe2a12cfd1c0b0dffb70660f7b0a",
+    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6ec6d3d58e8800df38fd50a6b7ee499",
+    "src/superclaude/cli/review/grader_eval/arms.py": "3db36c0453776f54677d0ed18cf8035afede6b38218f1173f8cafdd451429f98",
+    "src/superclaude/cli/review/grader_eval/batches.py": "6e44f3fbd820de3f4f283cf5776d8ecbc99e2634aa93d52d8edb0ad009253056",
+    "src/superclaude/cli/review/grader_eval/freeze.py": "6a7ef094210d0f95b1f3ed3ef53db18a6531186f3f91ca1dc00d0f91dcedb7cf",
+    "src/superclaude/cli/review/grader_eval/runner.py": "36b1d75ea0b209dde52916deae251197cfeaa45af733a18374d65dbad1110692",
+    "src/superclaude/cli/review/grader_eval/scorecard.py": "ab3319814ff43cfd546863f70337498dc6cbf83a0c80d601bf0d46a2d9db6342",
+    "src/superclaude/cli/review/grader_eval/scoring.py": "a38e75e85b8c10f4ba89b880e5999d4bba8240735cbb823f5e385b924d3ce48f",
+    "src/superclaude/cli/review/grader_eval/validity.py": "ff01924311bdf84dc7a5f3c84c9b62e39bcd1f945837d01fa37f8961c89e8393",
+    "src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json": "13bdd1ff4c749e8c1c91ca60959272e6d028990d6543c412c2d8dc3a86bca2c4",
+    "src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61",
+    "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py": "4ec51161bd70655b7e0c4190c5880195babfbfa20944024e91f0833cc3a198d4",
+    "tests/review/grader_eval/analysis-plan.md": "2826da8d770d93ba8af712dcda22d9ac9d7d8817d9160b7ed2c93d58b5d44e2a"
+  },
+  "arms": {
+    "tests/review/grader_eval/arms.json": "84a697a00dc073761847d1c0ddce796826b0149abc7f3de4cd5c09b65e08bf56",
+    "src/superclaude/cli/review/data/review-tiers.default.json": "debe9a48bfadbe9440bc4906930fa1508590d3017583faf466f015293fc9a2a0"
+  },
+  "environment": {
+    "git_head": "4b96cc382c099fe47756eb57a2416df38ddcc340",
+    "python": "3.11.15",
+    "uv_lock": "b6cd27dedf764ee04432e3aa380db0b7060fcc9c5c797a6ad1acc99c52e1eca4",
+    "src/superclaude/cli/pipeline/process.py": "3abd40b8909cd3b6a06b7f4fd75b38b0af5dddf70b77663b25dd97ed4b0f5b84",
+    "src/superclaude/cli/review/decide/eval/runner_env.py": "59349e35f45e22ab6eec90e46ad31317782cfc9f698b17b9b575f920b5e0491c",
+    "src/superclaude/cli/review/decide/eval/runner_judge.py": "2791a7717b7f482ab3c18f3a1184630fd31716ebb7b499a145a9d7652b59727f"
+  }
+}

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
