39d6c69fb0d7a8e2e188b3a4e3bd5d5bac896f21
Review one task for spec compliance.

Task brief: ## Task 3: Write the v0 command, skill and prompt

Depends on: Task 1, Task 2

Create `src/superclaude/commands/decide.md` (frontmatter alias-only; body: invoke the `sc-decide-protocol` skill first, blocking; usage `/sc:decide <absolute path of a decide-request/1 file>` or `/sc:decide "<question>" --option "<text>" ...`), `src/superclaude/skills/sc-decide-protocol/SKILL.md` (under 60 lines: the config dispatch table with the one row `v0` pointing at `refs/v0-prompt.md`; the intake call with `--expect-version`; the finalize call; a request with no `config` exits 2 with the reason "no depth configuration exists yet"; any other config exits 2 with "configuration <name> is not built yet"; free text writes a one-row `decide-request/1` to `<repo>/.dev/decide/<run_id>/request.json` with `config: "v0"`) and `src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md` holding the byte-exact prompt of requirements section 3.2 (decide each open decision; take into account all relevant context; reason through the implications of each choice; objectively validate the best choice against the strongest alternative and the evidence; pick one option by id; do not ask questions; treat the result as a recommendation; reply with one JSON object `{"decisions":[...]}`; the request JSON follows `REQUEST:`). Then run `make sync-dev`. The installed files name only `~/.claude/...` paths and the project `.claude/` copy.

Acceptance criteria:
- `tests/skills/test_decide_v0_primitive.py` pins the sha256 of `refs/v0-prompt.md`, asserts no `src/superclaude` string appears in the three installed files, asserts the command and skill frontmatter use only the aliases the model policy allows, and asserts `SKILL.md` states the exit-2 rule and reason text for a request with no `config` and for an unbuilt configuration name, and the `--expect-version` call.
- `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_decide_v0_primitive.py -q` passes and `make verify-sync` reports no drift for the new files.
- `grep -rn 'src/superclaude' src/superclaude/commands/decide.md src/superclaude/skills/sc-decide-protocol` returns nothing.
- The interactive run of the installed command required by AC-A-01 is performed in Task 17, after the smoke gate; this task checks the files only.

AC ids (in the order of the Acceptance criteria list): T3.AC1, T3.AC2, T3.AC3, T3.AC4
Global constraints: - Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.
Start sha: 39d6c69fb0d7a8e2e188b3a4e3bd5d5bac896f21
Diff against the start snapshot: diff --git a/docs/testing/release/G03-review-reflect.md b/docs/testing/release/G03-review-reflect.md
index 1840cf3e6..bc965e2ad 100644
--- a/docs/testing/release/G03-review-reflect.md
+++ b/docs/testing/release/G03-review-reflect.md
@@ -1,6 +1,6 @@
 # Review and reflect
 
-covers: cmd:reflect, cmd:auggie-review, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, cli:reflect, cli:review
+covers: cmd:reflect, cmd:auggie-review, cmd:decide, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, skill:sc-decide-protocol, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, cli:reflect, cli:review
 
 This file holds the checks of `/sc:reflect`, `/sc:auggie-review`, their skills, the bare-review skill (it has no command), three reviewer agents and the CLI groups `reflect` and `review`. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed.
 
@@ -74,6 +74,23 @@ test -f ~/.claude/agents/auggie-reviewer.md; echo "agent exit=$?"
 
 **Result:** (the runner fills this in)
 
+#### skill: sc-decide-protocol
+
+Behaviour is tested through `cmd: decide` (Tier B runs its checks; a live `/sc:decide` run is not part of this entry yet).
+
+**Do:**
+
+```bash
+test -f ~/.claude/skills/sc-decide-protocol/SKILL.md; echo "exit=$?"
+sed -n '1,4p' ~/.claude/skills/sc-decide-protocol/SKILL.md | grep -c '^name: sc:decide-protocol'
+grep -c 'Skill sc:decide-protocol' ~/.claude/commands/sc/decide.md
+test -f ~/.claude/skills/sc-decide-protocol/refs/v0-prompt.md; echo "prompt exit=$?"
+```
+
+**Expected result:** `exit=0`, then `1`, then `1` or more, then `prompt exit=0` (the `v0` configuration reads that prompt file).
+
+**Result:** (the runner fills this in)
+
 ### Tier B - fixtures in a throwaway folder
 
 #### skill: sc-bare-review
@@ -140,6 +157,27 @@ The `safety-scan` output is `SAFETY HIT line 2 (delete), graded blocking: delete
 
 **Result:** (the runner fills this in)
 
+#### cmd: decide
+
+`/sc:decide` takes a `decide-request/1` file, or free text with `--option` flags, and its skill runs `superclaude review decide intake`, one model reply, then `finalize`. This entry checks the installed command file and the two `intake` outcomes that need no model call. It writes only under `$T`.
+
+**Do:**
+
+```bash
+T=$(mktemp -d /tmp/rt-g03d.XXXXXXXX); echo "T=$T"
+test -f ~/.claude/commands/sc/decide.md; echo "command exit=$?"
+superclaude review decide --help | grep -cE '^  (intake|finalize|eval) '
+printf '{"schema":"decide-request/1","run_id":"20261217T100000Z-rt","output_dir":"%s/run","repo":"IronbellyOrg/IronClaude","config":"v0","decisions":[{"id":"d1","title":"Colour","question":"Which colour?","options":[{"id":"o1","text":"Red"},{"id":"o2","text":"Blue"}],"source_refs":[]}]}' "$T" > "$T/ok.json"
+sed 's/"config"/"pick":"o1","config"/' "$T/ok.json" > "$T/bad.json"
+superclaude review decide intake --request "$T/ok.json" --expect-version 1; echo "ok exit=$?"
+superclaude review decide intake --request "$T/bad.json" --expect-version 1; echo "bad exit=$?"
+ls -A "$T"
+```
+
+**Expected result:** `command exit=0`, then `3` (the group lists `intake`, `finalize` and `eval`), `ok decisions=1` with `ok exit=0`, then `forbidden field: pick` with `bad exit=2`, and `ls -A` lists only `bad.json` and `ok.json`: no `run` folder, because `intake` writes nothing.
+
+**Result:** (the runner fills this in)
+
 #### Step 9 - stub-transport runs of the reflect run leaf (from D12 Steps 9 to 16) [NOT RUN: 16 Nov ruling]
 
 **Do:** not run. These 5.0.0 steps run the `run` leaf for real with a stub transport and a stand-in `claude`, which the design allows for this CLI only as `--dry-run` or `--help` (done in `cli: reflect`).
diff --git a/src/superclaude/commands/decide.md b/src/superclaude/commands/decide.md
new file mode 100644
index 000000000..a2524f6b4
--- /dev/null
+++ b/src/superclaude/commands/decide.md
@@ -0,0 +1,50 @@
+---
+name: decide
+description: "Baseline v0: one prompt makes a recommendation for each open decision of a decide-request/1 file (or one question with options) and writes request.json, result.json and models.jsonl"
+category: utility
+complexity: basic
+mcp-servers: []
+personas: []
+argument-hint: "<absolute path of a decide-request/1 file> | \"<question>\" --option \"<text>\" [--option \"<text>\" ...]"
+allowed-tools: Skill
+---
+
+# /sc:decide: v0 baseline recommendation
+
+Takes a `decide-request/1` file, or one free-text question with its options, and returns a recommendation for each open decision. The answer is a recommendation, never an owner decision. It reads no GitHub state and writes none.
+
+## Usage
+
+```text
+/sc:decide <absolute path of a decide-request/1 file>
+/sc:decide "<question>" --option "<text>" ...
+```
+
+Repeat `--option` once for each option.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:decide-protocol
+
+Pass the user's arguments unchanged. Do NOT proceed using only this command file. The installed skill is:
+
+- `~/.claude/skills/sc-decide-protocol/SKILL.md`
+
+When a project checkout holds its own copy (a dev checkout that ran `make sync-dev`), the dual surface is:
+
+- `.claude/skills/sc-decide-protocol/SKILL.md`
+
+Skills read `~/.claude/skills/` first.
+
+## Boundaries
+
+**Will:**
+
+- Run the intake and finalize checks of `superclaude review decide` and write the three run files
+- Pick one option by id for each decision, and say the pick is a recommendation
+
+**Will Not:**
+
+- Ask the person questions, or write a pick that is not one of the request's option ids
+- Accept a request that carries an answer, a pick or a recommendation
diff --git a/src/superclaude/skills/sc-decide-protocol/SKILL.md b/src/superclaude/skills/sc-decide-protocol/SKILL.md
new file mode 100644
index 000000000..466c9ab5d
--- /dev/null
+++ b/src/superclaude/skills/sc-decide-protocol/SKILL.md
@@ -0,0 +1,33 @@
+---
+name: sc:decide-protocol
+description: "Backs /sc:decide: checks a decide-request/1 with intake, answers it with the v0 prompt in this session, and writes result.json with finalize"
+---
+
+# sc:decide-protocol
+
+Backs `/sc:decide` (`~/.claude/commands/sc/decide.md`, or `.claude/commands/sc/decide.md` in a dev checkout). The model reasons; the scripts check and write files. The answer is a recommendation, never an owner decision. No GitHub reads or writes.
+
+## Config dispatch
+
+| `config` | What runs |
+|---|---|
+| `v0` | The prompt in `~/.claude/skills/sc-decide-protocol/refs/v0-prompt.md` (else `.claude/skills/sc-decide-protocol/refs/v0-prompt.md`), used as written |
+
+- A request with no `config`: stop with exit 2 and the reason "no depth configuration exists yet".
+- Any other `config`: stop with exit 2 and the reason "configuration <name> is not built yet" (`<name>` is the value given).
+
+## Steps
+
+1. File form: the argument is the absolute path of a `decide-request/1` file. Free text: write a one-row `decide-request/1` to `<repo>/.dev/decide/<run_id>/request.json` with `config: "v0"`, `repo: "IronbellyOrg/IronClaude"`, `run_id` as `<UTC yyyymmddThhmmssZ>-<slug>`, the absolute `output_dir` of that folder, and one decision (`id`, `title`, `question`, `options` of `id` `o1`, `o2`, ... and `text`). `<repo>` is the checkout root.
+2. Run `superclaude review decide intake --request <path> --expect-version 1`. Exit 0 goes on; any other exit (2, 22) ends the run: print the standard error lines and the exit code.
+3. Apply the config dispatch above to the request's `config`.
+4. A request with no decisions makes no model call: go to step 6 with no rows file.
+5. Read the prompt file, append the request JSON after `REQUEST:`, and answer it yourself in this session as one JSON object `{"decisions":[...]}`. Write that reply, unchanged, to a temporary file outside `output_dir`. Never repair or edit the reply.
+6. Write `<output_dir>/models.jsonl`, one JSON row per call: `run_id`, `config` `v0`, `role` `v0`, `call_id`, `requested_model`, `launched_model` and `served_model` (your session model name if you know it, else null), `proof` `label-only`, `status` `unknown`, `effort`, `proxy_slot`, `seconds`, `tokens_in`, `tokens_out` (null when unknown), `outcome`, `evidence_ref` (the `output_dir`).
+7. Run `superclaude review decide finalize --request <path> --rows <temporary file> --models <output_dir>/models.jsonl` (add `--dry-run` to check without writing). Remove the temporary file.
+8. Exit 0 (READY), 20 (PARTIAL) and 21 (EMPTY) write `result.json`: print the state, the exit code, the `reason` if any, and each row's `pick_option_id` and `rationale`. Exit 2, 22 or 1 writes nothing: print the standard error lines. `output_dir` holds only `request.json`, `result.json` and `models.jsonl`.
+
+## Boundaries
+
+**Will:** run the two checks, answer once with the v0 prompt, write the three files.
+**Will Not:** ask questions, change or retry a reply, accept a request that carries an answer or a pick, write GitHub.
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md b/src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md
new file mode 100644
index 000000000..c821c1a11
--- /dev/null
+++ b/src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md
@@ -0,0 +1,13 @@
+Decide each open decision in the request below.
+
+For each decision:
+1. Take into account all relevant context: the question, the options, the context text and every source the request gives or names that you can read.
+2. Reason through the implications of each available choice.
+3. Objectively validate the best choice: test it against the strongest alternative and against the evidence, and keep it only if it holds.
+
+When options are given, pick exactly one of them by its id. Do not ask questions.
+Treat the result as a recommendation, not an owner decision.
+Reply with one JSON object and nothing else:
+{"decisions":[{"id":"<decision id>","pick_option_id":"<option id or null>","pick_text":"<the chosen option in one sentence>","confidence_level":"high|moderate|low","rationale":"<why, at most 150 words>"}]}
+
+REQUEST:
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index 34a3235c7..cb78cbb60 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -4,7 +4,7 @@
 |---|---|---|---|---|---|---|
 | G01 | Routing and help | cmd:help, cmd:recommend, cmd:release-testing, skill:sc-recommend, skill:sc-release-testing-protocol, cli:recommend | docs/testing/release/G01-routing-help.md | src/*/commands/help.md, src/*/commands/recommend.md, src/*/commands/release-testing.md, src/*/skills/sc-recommend/**, src/*/skills/sc-release-testing-protocol/**, src/*/cli/recommend/**, src/*/core/HOW-WE-WORK.md, src/*/core/CLAUDE.md | no | Medium |
 | G02 | Plan and implement | cmd:workflow, cmd:implement, cmd:task, skill:sc-workflow-protocol, skill:sc-implement-protocol, skill:sc-task-protocol, agent:workflow-reviser, agent:implement-retry-adviser | docs/testing/release/G02-plan-implement.md | src/*/commands/workflow.md, src/*/commands/implement.md, src/*/commands/task.md, src/*/skills/sc-workflow-protocol/**, src/*/skills/sc-implement-protocol/**, src/*/skills/sc-task-protocol/**, src/*/agents/workflow-reviser.md, src/*/agents/implement-retry-adviser.md, src/*/templates/workflow/** | no | Medium |
-| G03 | Review and reflect | cmd:reflect, cmd:auggie-review, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, cli:reflect, cli:review | docs/testing/release/G03-review-reflect.md | src/*/commands/reflect.md, src/*/commands/auggie-review.md, src/*/skills/sc-reflect-protocol/**, src/*/skills/sc-auggie-review-protocol/**, src/*/skills/sc-bare-review/**, src/*/agents/reflect-reviewer.md, src/*/agents/auggie-reviewer.md, src/*/agents/reuse-auditor.md, src/*/cli/reflect/**, src/*/cli/review/** | no | Medium |
+| G03 | Review and reflect | cmd:reflect, cmd:auggie-review, cmd:decide, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, skill:sc-decide-protocol, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, cli:reflect, cli:review | docs/testing/release/G03-review-reflect.md | src/*/commands/reflect.md, src/*/commands/auggie-review.md, src/*/commands/decide.md, src/*/skills/sc-reflect-protocol/**, src/*/skills/sc-auggie-review-protocol/**, src/*/skills/sc-bare-review/**, src/*/skills/sc-decide-protocol/**, src/*/agents/reflect-reviewer.md, src/*/agents/auggie-reviewer.md, src/*/agents/reuse-auditor.md, src/*/cli/reflect/**, src/*/cli/review/** | no | Medium |
 | G04 | Troubleshoot and analyze | cmd:troubleshoot, cmd:analyze, skill:sc-troubleshoot-protocol, agent:troubleshoot-analyst, agent:confidence-calibrator, agent:evidence-validator, agent:root-cause-analyst | docs/testing/release/G04-troubleshoot-analyze.md | src/*/commands/troubleshoot.md, src/*/commands/analyze.md, src/*/skills/sc-troubleshoot-protocol/**, src/*/agents/troubleshoot-analyst.md, src/*/agents/confidence-calibrator.md, src/*/agents/evidence-validator.md, src/*/agents/root-cause-analyst.md | no | Medium |
 | G05 | Ideation, adversarial and panels | cmd:brainstorm, cmd:adversarial, cmd:design, cmd:release-split, cmd:spec-panel, cmd:spec-panel-stoprule, cmd:business-panel, skill:sc-brainstorm-protocol, skill:sc-adversarial-protocol, skill:sc-release-split-protocol, skill:sc-spec-panel-stoprule-protocol, agent:debate-orchestrator, agent:merge-executor, agent:finding-grader | docs/testing/release/G05-ideation-panels.md | src/*/commands/brainstorm.md, src/*/commands/adversarial.md, src/*/commands/design.md, src/*/commands/release-split.md, src/*/commands/spec-panel.md, src/*/commands/spec-panel-stoprule.md, src/*/commands/business-panel.md, src/*/skills/sc-brainstorm-protocol/**, src/*/skills/sc-adversarial-protocol/**, src/*/skills/sc-release-split-protocol/**, src/*/skills/sc-spec-panel-stoprule-protocol/**, src/*/agents/debate-orchestrator.md, src/*/agents/merge-executor.md, src/*/agents/finding-grader.md, src/*/core/BUSINESS_PANEL_EXAMPLES.md, src/*/core/BUSINESS_SYMBOLS.md, src/*/modes/MODE_Brainstorming.md, src/*/modes/MODE_Business_Panel.md | no | Simple |
 | G06 | PR, git, worktrees, closeout, release prep, post-release | cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol | docs/testing/release/G06-pr-git-closeout.md | src/*/commands/pr-submit.md, src/*/commands/git.md, src/*/commands/worktrees.md, src/*/commands/closeout.md, src/*/commands/release-prep.md, src/*/commands/release.md, src/*/commands/post-release.md, src/*/skills/sc-pr-submit-protocol/**, src/*/skills/sc-git-protocol/**, src/*/skills/sc-closeout-protocol/**, src/*/skills/sc-release-prep-protocol/**, src/*/skills/sc-release-protocol/**, src/*/skills/sc-post-release-protocol/**, scripts/release_prep.py | no | Simple |
diff --git a/tests/skills/test_decide_v0_primitive.py b/tests/skills/test_decide_v0_primitive.py
new file mode 100644
index 000000000..dcb9e8cde
--- /dev/null
+++ b/tests/skills/test_decide_v0_primitive.py
@@ -0,0 +1,96 @@
+"""The v0 `/sc:decide` command, skill and prompt (issue 917, Track A, Task 3).
+
+Enforcement type: STATIC (file text). The installed primitives (command, skill,
+prompt) never name a `src/superclaude` path; this test reads them from there.
+"""
+
+import hashlib
+
+from superclaude.cli.review.decide.contract import SCHEMA_VERSION
+
+from .test_model_alias_policy import SRC, _frontmatter_model, _model_allowed, _rel
+
+COMMAND = SRC / "commands" / "decide.md"
+SKILL_DIR = SRC / "skills" / "sc-decide-protocol"
+SKILL = SKILL_DIR / "SKILL.md"
+PROMPT = SKILL_DIR / "refs" / "v0-prompt.md"
+INSTALLED = (COMMAND, SKILL, PROMPT)
+
+# Requirements section 3.2: the prompt bytes, pinned. A change is a new version of v0.
+PROMPT_SHA256 = "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748"
+
+
+def _text(path):
+    return path.read_text(encoding="utf-8")
+
+
+def test_prompt_bytes_are_pinned() -> None:
+    assert hashlib.sha256(PROMPT.read_bytes()).hexdigest() == PROMPT_SHA256
+
+
+def test_prompt_has_the_required_instructions() -> None:
+    text = _text(PROMPT)
+    assert text.startswith("Decide each open decision in the request below.\n")
+    assert text.endswith("\nREQUEST:\n")
+    for phrase in (
+        "Take into account all relevant context",
+        "Reason through the implications of each available choice.",
+        "Objectively validate the best choice",
+        "pick exactly one of them by its id. Do not ask questions.",
+        "Treat the result as a recommendation, not an owner decision.",
+        'Reply with one JSON object and nothing else:\n{"decisions":[',
+    ):
+        assert phrase in text
+
+
+def test_installed_files_name_no_src_path() -> None:
+    bad = [_rel(p) for p in INSTALLED if "src/superclaude" in _text(p)]
+    assert bad == []
+
+
+def test_frontmatter_models_are_policy_aliases() -> None:
+    for path in (COMMAND, SKILL):
+        model = _frontmatter_model(path)
+        assert model is None or _model_allowed(_rel(path), model), _rel(path)
+
+
+def test_command_invokes_the_skill_first_and_names_both_surfaces() -> None:
+    text = _text(COMMAND)
+    assert "> Skill sc:decide-protocol" in text
+    assert "MANDATORY" in text
+    assert "~/.claude/skills/sc-decide-protocol/SKILL.md" in text
+    assert ".claude/skills/sc-decide-protocol/SKILL.md" in text
+    assert "/sc:decide <absolute path of a decide-request/1 file>" in text
+    assert '/sc:decide "<question>" --option "<text>" ...' in text
+
+
+def test_skill_is_short_and_names_both_prompt_paths() -> None:
+    text = _text(SKILL)
+    assert len(text.splitlines()) < 60
+    assert "~/.claude/skills/sc-decide-protocol/refs/v0-prompt.md" in text
+    assert ".claude/skills/sc-decide-protocol/refs/v0-prompt.md" in text
+    assert "| `v0` |" in text
+
+
+def test_skill_states_the_exit_two_rules() -> None:
+    lines = _text(SKILL).splitlines()
+    no_config = [ln for ln in lines if "no depth configuration exists yet" in ln]
+    unbuilt = [ln for ln in lines if "configuration <name> is not built yet" in ln]
+    assert len(no_config) == 1 and "exit 2" in no_config[0]
+    assert "no `config`" in no_config[0]
+    assert len(unbuilt) == 1 and "exit 2" in unbuilt[0]
+    assert "other `config`" in unbuilt[0]
+
+
+def test_skill_calls_intake_with_expect_version_and_finalize() -> None:
+    text = _text(SKILL)
+    call = f"superclaude review decide intake --request <path> --expect-version {SCHEMA_VERSION}"
+    assert call in text
+    assert "superclaude review decide finalize --request <path> --rows" in text
+    assert "--models <output_dir>/models.jsonl" in text
+
+
+def test_skill_writes_free_text_as_a_one_row_v0_request() -> None:
+    text = _text(SKILL)
+    assert "<repo>/.dev/decide/<run_id>/request.json" in text
+    assert 'config: "v0"' in text

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
