6812d3ee6aff719116fd4cad67950a47737de4f5
Review one task for spec compliance.

Task brief: 
## Task 5: Correct the bare-review skill and the wizard's code list

Depends on: Task 1

Source: Reference 1 item 4; Reference 2 section D5, "Skill text, same pull request" (the replacement text is quoted there and is used word for word).

- `src/superclaude/skills/sc-bare-review/SKILL.md`: the bullet at lines 41 to 42 ("Non-zero exit → STOP ...") is replaced by the three bullets of the source: exit 3 (partial) is not a stop; exit 0 does not promise a merged report; any other non-zero exit is a stop. The next bullet (line 43) then starts "On exit 0 or 3, `Read` ..." and is otherwise unchanged.
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` line 10: the list of codes gains "**3** partial result (`swarm run` only)". The wizard's own success check (a stub run that must exit 0) is not changed.
- After the edit run `make sync-dev` and `make verify-sync`. Neither skill has a copy under `plugins/superclaude/skills/`.

Write the test first, in `tests/swarm/test_bare_review_parity.py`: the skill file `src/superclaude/skills/sc-bare-review/SKILL.md` holds the sentence "**Exit 3 (partial) is not a stop.**" and the bullet that starts "On exit 0 or 3,", and the wizard file holds "**3** partial result". Fails today (the text is not there). The partial scenario exiting 3 is already asserted through the helper changed in Task 1.

Acceptance criteria:
- [T5.AC1] The new test fails before the edit (`./artifacts/t5-fail.md`) and passes after it (`./artifacts/t5-pass.md`).
- [T5.AC2] `make verify-sync` reports no difference; only the two files under `src/superclaude/skills/` are changed for this task, and nothing under `.claude/` is staged.
- [T5.AC3] These files pass: `tests/swarm/test_bare_review_parity.py`, `tests/cli/test_install_retired_files.py`, `tests/unit/test_cli_install.py`.
- [T5.AC4] `grep -n 'src/superclaude' src/superclaude/skills/sc-bare-review/SKILL.md src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` shows no line added by this task.
- [T5.AC5] Start state: none, launch path unchanged: src/superclaude/skills/sc-bare-review/SKILL.md:38

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 6812d3ee6aff719116fd4cad67950a47737de4f5
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-bare-review/SKILL.md b/src/superclaude/skills/sc-bare-review/SKILL.md
index e1be359e5..b7caa111d 100644
--- a/src/superclaude/skills/sc-bare-review/SKILL.md
+++ b/src/superclaude/skills/sc-bare-review/SKILL.md
@@ -38,9 +38,10 @@ superclaude swarm run --lens bare-review --target <target> --output <output-dir>
   --transport openai_compat
 ```
 
-- **Non-zero exit → STOP**; surface stderr verbatim. Empty-target (IMM-4) and env-missing fail at
-  preflight before any reviewer dispatches.
-- On success, `Read` `<output-dir>/return-contract.yaml` and relay it. The CLI fans out the N
+- **Exit 3 (partial) is not a stop.** Some reviewers failed, but enough succeeded. Continue as for exit 0, say that the result is partial, and use only the `output_files` entries whose `status` is `success`.
+- **Exit 0 does not promise a merged report.** Read `merged_path` in the contract.
+- **Any other non-zero exit → STOP**; surface stderr verbatim. Exit 1 means the run failed or was refused (empty target and missing environment variables are refused before any reviewer starts). Exit 2 means a usage error.
+- On exit 0 or 3, `Read` `<output-dir>/return-contract.yaml` and relay it. The CLI fans out the N
   reviewers internally (no manual single-message dispatch), normalizes each into the §4 template,
   writes `bare-review-NN-<model>.md`, and emits the contract.
 
diff --git a/src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md b/src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md
index 2fa2c64f4..7cdbfcabc 100644
--- a/src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md
+++ b/src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md
@@ -7,7 +7,7 @@ Distilled from `.dev/swarm-wizard/SWARM-WIZARD-FACTS.md`, built from 7 `/sc:anal
 ## Subcommands (8)
 
 `run` · `scaffold` · `validate` · `validate-lenses` · `status` · `logs` · `attach` · `kill`.
-Always prefix `uv run`. Global exit codes: **0** ok · **1** rule/contract failure · **2** usage error.
+Always prefix `uv run`. Global exit codes: **0** ok · **1** rule/contract failure · **2** usage error · **3** partial result (`swarm run` only).
 
 ## `swarm run` — flag surface (the wizard's main build target)
 
diff --git a/tests/swarm/test_bare_review_parity.py b/tests/swarm/test_bare_review_parity.py
index 3c1ff1151..2974d3bd9 100644
--- a/tests/swarm/test_bare_review_parity.py
+++ b/tests/swarm/test_bare_review_parity.py
@@ -515,3 +515,16 @@ def test_bare_review_lens_prompt_ends_with_canonical_injection_guard() -> None:
         "CANONICAL_INJECTION_GUARD_SENTENCE unexpectedly short -- a regression "
         "to an empty/trivial guard would make the endswith check vacuous."
     )
+
+
+def test_skill_and_wizard_texts_name_exit_3_for_a_partial_result() -> None:
+    """Issue 1765, part 05: the two callers that read the exit code of
+    ``swarm run`` say that exit 3 (partial) is not a stop."""
+    skills = Path(__file__).resolve().parents[2] / "src/superclaude/skills"
+    skill = (skills / "sc-bare-review/SKILL.md").read_text(encoding="utf-8")
+    assert "**Exit 3 (partial) is not a stop.**" in skill
+    assert "\n- On exit 0 or 3, `Read` " in skill
+    wizard = (skills / "sc-swarm-wizard-protocol/refs/cli-contract.md").read_text(
+        encoding="utf-8"
+    )
+    assert "**3** partial result (`swarm run` only)" in wizard

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Additional context from the implementer (facts to verify, not evidence that a criterion is met)
- make sync-dev was run after the two edits, then make verify-sync, which ended with the line "All components in sync." and exit code 0. Both write only ignored development copies; nothing of those copies is staged (the index holds no staged change at all at this point of the run).
- Neither skill has a copy under plugins/superclaude/skills/.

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
