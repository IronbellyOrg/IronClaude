ac007c16c068de646583c2f23cbbd8231dde3216
Review one task for spec compliance.

Task brief: ## Task 6: Pin the guide bullet in the routing-guide test

Depends on: Task 4, Task 5

Edit `tests/core/test_how_we_work_routing_table.py`. After the peer-rule tests, add a `_SCOPE_HEADING` constant (the bold lead of the new bullet), a `_SCOPE_CLAUSES` map of clause name to exact phrase, a `_scope_group(text)` helper that reads from that bullet to the next `\n- **`, and `_check_scope_group(text)`. Add tests that mirror the peer tests: the bullet is inside `## Orca coordination` and before the peer bullet; it is outside the three machine-read blocks; it uses installed references only and is ASCII; it points to `WC-19 in ~/.claude/WORKER-CONTRACT.md`; it names the WC-18 exception; and parametrized tests that remove each clause (and turn each MUST into "may") and require `_check_scope_group` to fail. Add one test that reads `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and finds the same bullet, so a mirror that drifts fails here as well as in the parity test.

Acceptance criteria:
- `tests/core/test_how_we_work_routing_table.py` contains the scope tests above, one clause entry per clause in the new guide bullet, and `uv run pytest tests/core/test_how_we_work_routing_table.py tests/skills/test_worker_contract.py tests/commands/test_routing_plugin_parity.py` passes.
- Evidence in `./artifacts/removal-check-guide.log`: a run with one scope clause deleted from a temporary copy of the guide showing the matching test fails, and a normal run showing it passes.
- The issue's regression gate is run after the last repository edit and its result is written to `./artifacts/regression-gate.log`: `uv run pytest`, `make lint` and `make verify-sync` all exit 0, or each failure is listed with the proof that it also fails on a clean `origin/integration` checkout.

AC ids, in the order of the Acceptance criteria bullets: T6.AC1, T6.AC2, T6.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: ac007c16c068de646583c2f23cbbd8231dde3216
Diff against the start snapshot: diff --git a/tests/core/test_how_we_work_routing_table.py b/tests/core/test_how_we_work_routing_table.py
index 5bc729455..39f1a43fe 100644
--- a/tests/core/test_how_we_work_routing_table.py
+++ b/tests/core/test_how_we_work_routing_table.py
@@ -1079,3 +1079,92 @@ def test_peer_check_fails_when_must_becomes_may(name):
     text = _text().replace(phrase, phrase.replace("MUST", "may"))
     with pytest.raises(AssertionError):
         _check_peer_group(text)
+
+
+# --- project scope of every listing (issue 1094; full rule is WC-19 in WORKER-CONTRACT.md) ---
+
+_SCOPE_HEADING = "- **A coordinator reads only its own project's sessions.**"
+_PLUGIN_GUIDE = _REPO / "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md"
+# clause name -> exact phrase the guide must state
+_SCOPE_CLAUSES = {
+    "points-to-contract": "WC-19 in `~/.claude/WORKER-CONTRACT.md`",
+    "inbox-own-run": "MUST keep only inbox messages whose `run_id` equals the Run it is bound to",
+    "worker-list-own-run": "run `worker-list` with `--run <that Run>`",
+    "listings-own-project": "MUST keep only rows under its project's own worktree folder",
+    "repo-id-second-check": "the repo id is a second check only",
+    "unknown-is-foreign": "a row whose project cannot be established MUST be treated as foreign",
+    "filter-before-read": "MUST filter before any screen, transcript or worker read and before any relay",
+    "sweep-report-filtered": "MUST filter the rows of the `/sc:sweep` report the same way",
+    "title-not-identity": "A title match such as `issue-` MUST NOT be taken as proof that a session belongs to the project.",
+    "foreign-ignored": "A coordinator MUST ignore a foreign session: it MUST NOT monitor it, relay for it, resume it or start it",
+    "no-foreign-relay": "MUST NOT relay a foreign worker's question as its own project's",
+    "wc18-only-exception": "The only exception is the read-only peer question of WC-18",
+}
+
+
+def _scope_group(text: str) -> str:
+    start = text.index(_SCOPE_HEADING)
+    end = text.find("\n- **", start + 1)
+    return text[start : end if end != -1 else len(text)]
+
+
+def _check_scope_group(text: str) -> None:
+    group = _scope_group(text)
+    for name, phrase in _SCOPE_CLAUSES.items():
+        assert phrase in group, f"scope rule: missing {name}"
+
+
+def test_orca_coordination_states_the_scope_rule_before_the_peer_rule():
+    text = _text()
+    orca = text[text.index("## Orca coordination") :]
+    assert _SCOPE_HEADING in orca
+    assert orca.index(_SCOPE_HEADING) < orca.index(_PEER_HEADING)
+    _check_scope_group(text)
+
+
+def test_scope_rule_is_outside_the_machine_read_tables():
+    text = _text()
+    for begin, end in (
+        (_LEVEL_BEGIN, _LEVEL_END),
+        (_ROUTE_BEGIN, _ROUTE_END),
+        (_OTHER_BEGIN, _OTHER_END),
+    ):
+        assert "WC-19" not in _block(text, begin, end)
+
+
+def test_scope_rule_uses_installed_references_only():
+    group = _scope_group(_text())
+    assert "src/superclaude" not in group
+    assert group.isascii()
+
+
+def test_scope_rule_never_says_may():
+    assert not re.search(r"\bmay\b", _scope_group(_text()))
+
+
+def test_scope_rule_leaves_the_peer_group_unchanged():
+    # The peer tests read from the peer heading to the next top-level bullet.
+    assert "WC-19" not in _peer_group(_text())
+
+
+def test_plugin_mirror_holds_the_scope_rule():
+    mirror = _PLUGIN_GUIDE.read_text(encoding="utf-8")
+    assert _SCOPE_HEADING in mirror
+    _check_scope_group(mirror)
+
+
+@pytest.mark.parametrize("name", sorted(_SCOPE_CLAUSES))
+def test_scope_check_fails_when_a_clause_is_removed(name):
+    text = _text().replace(_SCOPE_CLAUSES[name], "")
+    with pytest.raises(AssertionError):
+        _check_scope_group(text)
+
+
+@pytest.mark.parametrize(
+    "name", sorted(n for n, p in _SCOPE_CLAUSES.items() if "MUST" in p)
+)
+def test_scope_check_fails_when_must_becomes_may(name):
+    phrase = _SCOPE_CLAUSES[name]
+    text = _text().replace(phrase, phrase.replace("MUST", "may"))
+    with pytest.raises(AssertionError):
+        _check_scope_group(text)

diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/removal-check-guide.log b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/removal-check-guide.log
new file mode 100644
index 000000000..2ec29ad16
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/removal-check-guide.log
@@ -0,0 +1,21 @@
+normal copy: all 12 scope clauses present
+caught   : filter-before-read: scope rule: missing filter-before-read
+caught   : foreign-ignored: scope rule: missing foreign-ignored
+caught   : inbox-own-run: scope rule: missing inbox-own-run
+caught   : listings-own-project: scope rule: missing listings-own-project
+caught   : no-foreign-relay: scope rule: missing no-foreign-relay
+caught   : points-to-contract: scope rule: missing points-to-contract
+caught   : repo-id-second-check: scope rule: missing repo-id-second-check
+caught   : sweep-report-filtered: scope rule: missing sweep-report-filtered
+caught   : title-not-identity: scope rule: missing title-not-identity
+caught   : unknown-is-foreign: scope rule: missing unknown-is-foreign
+caught   : wc18-only-exception: scope rule: missing wc18-only-exception
+caught   : worker-list-own-run: scope rule: missing worker-list-own-run
+plugin mirror byte-identical to source guide: True
+removal caught for 12 of 12 clauses
+--- pytest
+
+============================= 1157 passed in 2.33s =============================
+--- ruff
+All checks passed!
+1 file already formatted

diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/regression-gate.log b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/regression-gate.log
new file mode 100644
index 000000000..444f728fa
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/regression-gate.log
@@ -0,0 +1,48 @@
+== uv run pytest -q -p no:cacheprovider
+  /home/coder/workspaces/worktrees/IronClaude/issue-1094/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
+  /home/coder/workspaces/worktrees/IronClaude/issue-1094/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
+  /home/coder/workspaces/worktrees/IronClaude/issue-1094/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_wrong_operand_state_mutation_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1094/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_loaded_start_index' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1094/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
+= 3 failed, 30670 passed, 60 skipped, 2 xfailed, 9 warnings in 1858.45s (0:30:58) =
+pytest rc=1
+== make lint
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+lint rc=0
+== make verify-sync
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+verify-sync rc=0
+done
+== the 3 failures also fail without this change
+Clean copy: every tracked file of this checkout at HEAD c68491f1675e985874cfc9b7528d2f94b2339f08 (origin/integration when this branch was rebased; it has since moved), with the five edited files restored from HEAD, exported to a scratch folder outside the repository.
+Command: uv run pytest -q -p no:cacheprovider <the three tests below>
+Result there: 3 failed in 93.07s
+  FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+  FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module  (cause: the test runs python -m ruff and this environment has "No module named ruff")
+  FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message  (cause: the real CLI sent 0 requests to the fake gateway, expected 1)
+All three are environment failures unrelated to the WC-19 wording, the guide bullet or the two edited test files. Full run of this change: 3 failed, 30670 passed, 60 skipped, 2 xfailed. make lint and make verify-sync exit 0.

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
