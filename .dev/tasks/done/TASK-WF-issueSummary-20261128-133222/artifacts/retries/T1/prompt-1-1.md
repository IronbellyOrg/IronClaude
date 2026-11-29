231da9cea87937b7c8d794893bd3458159d6b2ab
Review one task for spec compliance.

Task brief: ## Task 1: Skip relative prose contract paths during extraction

In `src/superclaude/cli/sweep/probes.py`, change `_CONTRACT_PATH_RE` and `_QUOTED_CONTRACT_RE` (used by `_contract_candidates`) so a match must start at a path boundary: a relative token such as `.dev/issuecleanup/x/return-contract.yaml` no longer yields the false absolute `/issuecleanup/x/return-contract.yaml`. The relative token is skipped (the smallest correction the source permits); it is not resolved against the worker worktree. Flag-style report folders still resolve through `report_folders` in `src/superclaude/cli/sweep/models.py`, unchanged. Add tests to `tests/sweep/test_probes_allowlist.py` next to `test_relative_report_dir_resolves_against_the_worker_worktree`.

Acceptance criteria:
- A task or body text holding a relative `.dev/.../return-contract.yaml` produces no candidate path, and no source note is forced for it.
- A real absolute path, a quoted absolute path with spaces, and a path followed by punctuation still produce the same candidates as before; a repeated candidate is listed once; an absolute path outside the permitted roots is still rejected by `_read_contracts`.
- `_contract_for` in `src/superclaude/cli/sweep/classify.py` is unaffected: with no worktree and with several workers sharing one worktree, each worker still gets only its own contract or none (shared-worktree fixture added to `tests/sweep/test_classify.py`).
- `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_classify.py` passes.

AC ids (source order):
T1.AC1: A task or body text holding a relative `.dev/.../return-contract.yaml` produces no candidate path, and no source note is forced for it.
T1.AC2: A real absolute path, a quoted absolute path with spaces, and a path followed by punctuation still produce the same candidates as before; a repeated candidate is listed once; an absolute path outside the permitted roots is still rejected by `_read_contracts`.
T1.AC3: `_contract_for` in `src/superclaude/cli/sweep/classify.py` is unaffected: with no worktree and with several workers sharing one worktree, each worker still gets only its own contract or none (shared-worktree fixture added to `tests/sweep/test_classify.py`).
T1.AC4: `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_classify.py` passes.
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: 231da9cea87937b7c8d794893bd3458159d6b2ab
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 8875b67a1..82640911d 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -1084,7 +1084,13 @@ def _task_body(task: dict) -> str | None:
     return _text(parsed.get("body")) if isinstance(parsed, dict) else None
 
 
-_CONTRACT_PATH_RE = re.compile(rf"(/[^\s'\"`<>()]*/{re.escape(CONTRACT_FILE)})")
+# The lookbehind keeps a relative token such as ``.dev/x/return-contract.yaml`` from yielding
+# its tail ``/x/return-contract.yaml`` as a false absolute path (issue 766).
+# shortcut: a relative prose path is skipped, not resolved against the worktree; resolve it
+# only if a worker names its contract that way and nothing else (flag folders already resolve).
+_CONTRACT_PATH_RE = re.compile(
+    rf"(?<![\w.~-])(/[^\s'\"`<>()]*/{re.escape(CONTRACT_FILE)})"
+)
 # A quoted full path may hold spaces; it is one value, read whole before the bare scan.
 _QUOTED_CONTRACT_RE = re.compile(rf"([\"'])(/[^\"'\n]*/{re.escape(CONTRACT_FILE)})\1")
 
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index f5a7bd07a..cf8ab5a70 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -1705,6 +1705,27 @@ def test_relative_report_dir_names_the_contract_under_the_worker_worktree():
     assert classify_module._contract_for(host, (a, b), [host]) is b
 
 
+def test_workers_sharing_one_worktree_each_get_only_their_own_contract():
+    # Issue 766: relative prose paths are no longer collected, so a shared worktree with two
+    # contracts must never hand one worker the other's contract by the worktree fallback.
+    a_host = orca("D1", worktree_path="/w1", task_spec_text="--report-dir /w1/.dev/r/a")
+    b_host = orca("D2", worktree_path="/w1", task_spec_text="--report-dir /w1/.dev/r/b")
+    prose = orca(
+        "D3", worktree_path="/w1", task_spec_text="see .dev/r/c/return-contract.yaml"
+    )
+    a = contract("failed", path="/w1/.dev/r/a/return-contract.yaml")
+    b = contract("succeeded", path="/w1/.dev/r/b/return-contract.yaml")
+    rows = [a_host, b_host, prose]
+    assert classify_module._contract_for(a_host, (a, b), rows) is a
+    assert classify_module._contract_for(b_host, (a, b), rows) is b
+    # A worker that names no collected contract gets none: the worktree holds several rows
+    # and several contracts, so the fallback never picks one.
+    assert classify_module._contract_for(prose, (a, b), rows) is None
+    # With no worktree path at all there is no fallback either.
+    unplaced = orca("D4", task_spec_text="see .dev/r/c/return-contract.yaml")
+    assert classify_module._contract_for(unplaced, (a, b), [unplaced]) is None
+
+
 def test_fr013_frozen_row_makes_its_worktree_a_frozen_plan(now):
     host = orca(
         "D1",
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index c586c9d4b..d90708428 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -1806,6 +1806,71 @@ def test_quoted_contract_path_is_one_candidate_with_no_bogus_tail(text, expected
     assert probes._contract_candidates(obs) == tuple(Path(p) for p in expected)
 
 
+@pytest.mark.parametrize(
+    "text",
+    [
+        "the contract is .dev/issuecleanup/x/return-contract.yaml today",
+        "see ./reports/run/return-contract.yaml",
+        "see ../up/run/return-contract.yaml",
+        "see ~/home/run/return-contract.yaml",
+        '"rel dir/x/return-contract.yaml"',
+        "reports/run/return-contract.yaml.",
+    ],
+)
+def test_relative_prose_contract_path_is_not_read_as_an_absolute_path(text):
+    # Issue 766: the tail of a relative token must not become a false absolute path,
+    # with or without a worktree to resolve it against.
+    for worktree in (None, "/w1"):
+        obs = probes.OrcaObservation(
+            run=RUN1,
+            dispatch=did(1),
+            worktree_path=worktree,
+            task_spec_text=text,
+            body_text=text,
+        )
+        assert probes._contract_candidates(obs) == ()
+
+
+@pytest.mark.parametrize(
+    "text, expected",
+    [
+        ("--contract=/r/x/return-contract.yaml", ("/r/x/return-contract.yaml",)),
+        ("(/r/x/return-contract.yaml)", ("/r/x/return-contract.yaml",)),
+        ("path:/r/x/return-contract.yaml,", ("/r/x/return-contract.yaml",)),
+        ("/r/x/return-contract.yaml", ("/r/x/return-contract.yaml",)),
+        # a relative and an absolute path in one text: only the absolute one is a candidate
+        (
+            ".dev/a/return-contract.yaml and /r/b/return-contract.yaml",
+            ("/r/b/return-contract.yaml",),
+        ),
+        # a repeated candidate is listed once
+        (
+            "/r/x/return-contract.yaml then /r/x/return-contract.yaml",
+            ("/r/x/return-contract.yaml",),
+        ),
+    ],
+)
+def test_absolute_contract_path_after_punctuation_is_still_a_candidate(text, expected):
+    obs = probes.OrcaObservation(run=RUN1, dispatch=did(1), body_text=text)
+    assert probes._contract_candidates(obs) == tuple(Path(p) for p in expected)
+
+
+def test_relative_prose_contract_path_gives_no_outside_root_source(sweep_root):
+    # A relative token is skipped, so it adds no "outside root" source row (issue 766).
+    text = "write the result to .dev/issuecleanup/x/return-contract.yaml"
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch=did(1), worktree_path="/w1", task_spec_text=text
+        )
+    ]
+    sources: list = []
+    records = probes._read_contracts(
+        rows, (sweep_root.root,), datetime(2026, 11, 1, tzinfo=timezone.utc), sources
+    )
+    assert records == ()
+    assert sources == []
+
+
 def test_symlink_out_contract_is_outside_root(
     sweep_root, patch_orca, patch_git, clock, tmp_path
 ):


Codegraph context
index_state: fresh
checked_at: 2026-11-29T04:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766
Standing line: call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: `_contract_candidates` is called by `_read_contracts` (src/superclaude/cli/sweep/probes.py) and by three tests in tests/sweep/test_probes_allowlist.py; `_CONTRACT_PATH_RE` is used only inside `_contract_candidates`. `_contract_for` (src/superclaude/cli/sweep/classify.py:570) matches contract paths by report folder or by `str(path) in text`; it is unchanged.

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
