ac9df5e4fe6fda142d4216fa232593d97144ca4c
Review one task for spec compliance.

Task brief: ## Task 5: Pin the contract clauses in the worker-contract test

Depends on: Task 3

Edit `tests/skills/test_worker_contract.py`. Add one `RULE_PHRASES` entry per WC-19 clause, with keys starting `scope-` (for example `scope-own-project-only`, `scope-inbox-own-run`, `scope-listings-own-project`, `scope-filter-before-read`, `scope-sweep-report-filtered`, `scope-title-not-identity`, `scope-foreign-ignored`, `scope-wc18-only-exception`, `scope-no-foreign-relay`), each holding the exact phrase from the contract. The existing parametrized `test_rule_check_fails_when_rule_removed` then removes each phrase and requires the check to fail, so deleting any clause fails a test. Also add `test_scope_rule_section_never_says_may` (the section from the WC-19 heading to the WC-18 heading has no `\bmay\b`), `test_scope_rule_sits_before_wc18` (the WC-19 heading comes before the WC-18 heading), a test that the two pointer sentences (the sweep paragraph and WC-16) are present, and a `MUST` to "may" mutation test for the `scope-` entries in the style of `test_peer_rule_check_fails_when_must_becomes_may`.

Acceptance criteria:
- `tests/skills/test_worker_contract.py` has one `scope-` entry per clause of the WC-19 clause list, and `uv run pytest tests/skills/test_worker_contract.py` passes.
- Evidence in `./artifacts/removal-check-contract.log`: the output of a run with one WC-19 clause deleted from a temporary copy of the contract (through the tests' `_patched_copy` pattern or a manual copy outside the repository) showing the matching `scope-` test fails, and a normal run showing it passes.
- `make lint` passes for the edited test file, and no existing `RULE_PHRASES` key is renamed or removed.

AC ids, in the order of the Acceptance criteria bullets: T5.AC1, T5.AC2, T5.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: ac9df5e4fe6fda142d4216fa232593d97144ca4c
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index fce931fa9..cdb888585 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -737,6 +737,90 @@ RULE_PHRASES = {
             "Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection."
         ],
     ),
+    # Project scope of every listing (issue 1094, WC-19): one entry per clause, so that
+    # test_rule_check_fails_when_rule_removed removes each clause on its own.
+    "scope-own-project-only": (
+        None,
+        ["A coordinator MUST read only its own project's sessions."],
+    ),
+    "scope-inbox-own-run": (
+        None,
+        [
+            "MUST keep only inbox messages whose `run_id` equals the Run it is bound to (`orca orchestration run-current`)"
+        ],
+    ),
+    "scope-inbox-no-other-message": (
+        None,
+        ["MUST NOT read, relay or act on any other message"],
+    ),
+    "scope-worker-list-own-run": (
+        None,
+        ["It runs `worker-list` with `--run <that Run>`."],
+    ),
+    "scope-listings-own-project": (
+        None,
+        [
+            "MUST keep only rows of its own project: rows whose worktree path is under the project's own worktree folder"
+        ],
+    ),
+    "scope-repo-id-second-check": (
+        None,
+        [
+            "The repo id is a second check and is never enough alone, because older worktrees still carry a stale project id."
+        ],
+    ),
+    "scope-unknown-is-foreign": (
+        None,
+        ["A row whose project cannot be established MUST be treated as foreign."],
+    ),
+    "scope-filter-before-read": (
+        None,
+        [
+            "A coordinator MUST filter before any screen, transcript or worker read and before any relay of a session's content."
+        ],
+    ),
+    "scope-sweep-report-filtered": (
+        None,
+        [
+            "A coordinator MUST filter the rows of the `/sc:sweep` report the same way, because its discovery of worktrees is host-wide."
+        ],
+    ),
+    "scope-title-not-identity": (
+        None,
+        [
+            "A coordinator MUST NOT take a title match such as `issue-` as proof that a session belongs to its project."
+        ],
+    ),
+    "scope-foreign-ignored": (
+        None,
+        [
+            "A coordinator MUST ignore a foreign session: it MUST NOT monitor it, relay for it, resume it or start it."
+        ],
+    ),
+    "scope-no-foreign-relay": (
+        None,
+        [
+            "A coordinator MUST NOT relay a foreign worker's question as its own project's."
+        ],
+    ),
+    "scope-wc18-only-exception": (
+        None,
+        [
+            "The only exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which reads none of that project's sessions."
+        ],
+    ),
+    "scope-pointer-in-sweep": (
+        None,
+        [
+            "Each of those listings is first filtered to the coordinator's own project (WC-19)."
+        ],
+    ),
+    "scope-pointer-in-wc16": (
+        None,
+        [
+            "Rows of the `/sc:sweep` report that belong to another project are ignored under WC-19, because the report's discovery of worktrees is host-wide."
+        ],
+    ),
 }
 
 GUARD_LINE = (
@@ -1480,6 +1564,52 @@ def test_peer_rule_section_never_says_may():
     assert not re.search(r"\bmay\b", section), "WC-18 must use MUST, never 'may'"
 
 
+_SCOPE_HEADING = "### WC-19. Project scope of every listing"
+_SCOPE_MUST_RULES = sorted(
+    rule
+    for rule, (_, phrases) in RULE_PHRASES.items()
+    if rule.startswith("scope-") and any("MUST" in p for p in phrases)
+)
+
+
+def _scope_section(text: str) -> str:
+    start = text.index(_SCOPE_HEADING)
+    return text[start : text.index("### WC-18. Peer coordinator question", start)]
+
+
+@pytest.mark.parametrize("rule", _SCOPE_MUST_RULES)
+def test_scope_rule_check_fails_when_must_becomes_may(rule, tmp_path, monkeypatch):
+    text = _contract()
+    for phrase in RULE_PHRASES[rule][1]:
+        text = text.replace(phrase, phrase.replace("MUST", "may"))
+    _patched_copy(tmp_path, monkeypatch, text)
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), rule)
+
+
+def test_scope_rule_section_never_says_may():
+    assert not re.search(r"\bmay\b", _scope_section(_contract())), (
+        "WC-19 must use MUST, never 'may'"
+    )
+
+
+def test_scope_rule_sits_directly_before_wc18():
+    # Placed so the WC-18 section scans (never-says-may, first sentence of the duties) are unchanged.
+    text = _contract()
+    assert text.count(_SCOPE_HEADING) == 1
+    section = _scope_section(text)
+    assert len(section.splitlines()) > 5, "WC-19 section must not be empty"
+    after = text[text.index(_SCOPE_HEADING) + len(section) :]
+    assert after.startswith("### WC-18. Peer coordinator question (read-only)")
+
+
+def test_wc3_wc13_wc17_do_not_point_to_the_scope_rule():
+    text = _contract()
+    for tag in ("**WC-3.", "**WC-13.", "**WC-17."):
+        bullet = next(ln for ln in text.splitlines() if tag in ln)
+        assert "WC-19" not in bullet, tag
+
+
 def test_wc3_wc13_wc17_stay_without_peer_route():
     # No worker gains a peer route: those bullets must not mention WC-18 or a peer.
     text = _contract()

diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/removal-check-contract.log b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/removal-check-contract.log
new file mode 100644
index 000000000..69f1905fb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/removal-check-contract.log
@@ -0,0 +1,24 @@
+scope entries: 15
+normal copy: all scope pins pass: True
+caught   : scope-own-project-only: scope-own-project-only: missing phrase "A coordinator MUST read only i
+caught   : scope-inbox-own-run: scope-inbox-own-run: missing phrase 'MUST keep only inbox messages who
+caught   : scope-inbox-no-other-message: scope-inbox-no-other-message: missing phrase 'MUST NOT read, relay or 
+caught   : scope-worker-list-own-run: scope-worker-list-own-run: missing phrase 'It runs `worker-list` with 
+caught   : scope-listings-own-project: scope-listings-own-project: missing phrase "MUST keep only rows of its
+caught   : scope-repo-id-second-check: scope-repo-id-second-check: missing phrase 'The repo id is a second ch
+caught   : scope-unknown-is-foreign: scope-unknown-is-foreign: missing phrase 'A row whose project cannot b
+caught   : scope-filter-before-read: scope-filter-before-read: missing phrase "A coordinator MUST filter be
+caught   : scope-sweep-report-filtered: scope-sweep-report-filtered: missing phrase 'A coordinator MUST filter
+caught   : scope-title-not-identity: scope-title-not-identity: missing phrase 'A coordinator MUST NOT take 
+caught   : scope-foreign-ignored: scope-foreign-ignored: missing phrase 'A coordinator MUST ignore a for
+caught   : scope-no-foreign-relay: scope-no-foreign-relay: missing phrase "A coordinator MUST NOT relay a
+caught   : scope-wc18-only-exception: scope-wc18-only-exception: missing phrase "The only exception is the r
+caught   : scope-pointer-in-sweep: scope-pointer-in-sweep: missing phrase "Each of those listings is firs
+caught   : scope-pointer-in-wc16: scope-pointer-in-wc16: missing phrase "Rows of the `/sc:sweep` report 
+removal caught for 15 of 15 clauses
+--- pytest tests/skills/test_worker_contract.py
+
+============================= 1031 passed in 2.09s =============================
+--- ruff
+All checks passed!
+1 file already formatted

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
