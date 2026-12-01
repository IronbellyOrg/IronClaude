36fd1fb7fd700b3b5a2eaaad1bda0fc623f89543
Review one task for spec compliance.

Task brief: ## Task 18: Add a text-agreement test for claim, skill and contract

Depends on: Task 12, Task 13, Task 15

Add `tests/skills/test_issue_handoff_agreement.py` (new), reading `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md` and `src/superclaude/core/WORKER-CONTRACT.md` the way `tests/issue_pipeline/test_brief.py` reads the contract (the module constant `CONTRACT`). Assert that the three files name the coordinator as the starter of the work agent for `worktree` and `full`; that `claim.md` Wave 8 names `handoff-create` and no `orca agent launch`; that the contract names `worker-start` in the Handoff duty and keeps the order H1 to H10 (the words discover, validate, eligibility, count, retire, enforce, intent, start, read back, verify in that order); that step H2 names the comparison of each input hash with the file on disk and a refusal that starts nothing; that the `full-submit` refusal of step H3 comes before `adopt-create` in the order; that step H7 names `handoff-mark --to start-reserved` as the creator of the start intent; that the contract says `pending` is called once per start intent and that the Run id comes from Orca; and that no installed file adds a `src/superclaude` path.

Acceptance criteria:
- The test fails when any one of the three files is reverted to the old "the claim launches the agent" wording.
- The test fails when the Handoff duty steps are reordered, when step H2 loses the hash comparison, and when the `full-submit` refusal moves after `adopt-create`.
- The test passes on the files as edited by Tasks 12, 13 and 15, and `make lint` is clean for the new test.

AC ids: T18.AC1, T18.AC2, T18.AC3 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: 36fd1fb7fd700b3b5a2eaaad1bda0fc623f89543
Diff against the start snapshot: diff --git a/tests/skills/test_issue_handoff_agreement.py b/tests/skills/test_issue_handoff_agreement.py
new file mode 100644
index 000000000..80d4fd48f
--- /dev/null
+++ b/tests/skills/test_issue_handoff_agreement.py
@@ -0,0 +1,230 @@
+"""Text-agreement test for the coordinator-owned handoff (issue 949, plan Task 18).
+
+Enforcement type: STATIC (installed primitive text). The claim reference, the
+skill overview and the worker contract must all say the same thing: after a
+claim at level `worktree` or `full`, the claim writes a handoff and the
+coordinator starts the one work agent with `worker-start`. The checks are plain
+functions over the three texts, so the mutation tests below can run them on
+altered copies held in memory (the real files are never written).
+"""
+
+import re
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+CLAIM = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/claim.md"
+SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol/SKILL.md"
+CONTRACT = ROOT / "src/superclaude/core/WORKER-CONTRACT.md"
+
+STEP_WORDS = [
+    "discover",
+    "validate",
+    "eligibility",
+    "count",
+    "retire",
+    "enforce",
+    "intent",
+    "start",
+    "read back",
+    "verify",
+]
+
+
+def _section(text: str, start: str, end: str) -> str:
+    a = text.index(start)
+    return text[a : text.index(end, a + len(start))]
+
+
+def _duty(contract: str) -> str:
+    return _section(contract, "- **Handoff duty", "- **Closure clause")
+
+
+def _steps(contract: str) -> dict[int, tuple[str, str]]:
+    """Return {n: (label, body)} for the steps H1..Hn, in the order written."""
+    duty = _duty(contract)
+    marks = list(re.finditer(r"^\s+\d+\. \*\*H(\d+) ([^*]+?)\.\*\*", duty, re.M))
+    steps: dict[int, tuple[str, str]] = {}
+    order = []
+    for i, m in enumerate(marks):
+        end = marks[i + 1].start() if i + 1 < len(marks) else len(duty)
+        n = int(m.group(1))
+        order.append(n)
+        steps[n] = (m.group(2).lower(), duty[m.end() : end])
+    assert order == list(range(1, 11)), f"steps H1..H10 not in order: {order}"
+    return steps
+
+
+def check_texts(claim: str, skill: str, contract: str) -> None:
+    # Coordinator starts the work agent, in all three files.
+    assert "The claim starts no agent for them" in claim
+    assert (
+        "starts the only work agent in the issue worktree with `worker-start`" in claim
+    )
+    assert "which starts the one work agent there with `worker-start`" in skill
+    assert (
+        "the coordinator, not the claim, starts the work agent at the chosen level"
+        in skill
+    )
+    assert "are started by the coordinator through the Handoff duty" in contract
+    assert "A claim at one of these levels starts no agent" in contract
+    for old in (
+        "launches an agent in it",
+        "launch one agent there",
+        "launch one agent in it",
+        "Wave 8, launch",
+        "Wave 8: launch",
+        "The coordinator starts a worker only for a `none` claim",
+        "starts no worker for levels",
+    ):
+        for name, text in (("claim", claim), ("skill", skill), ("contract", contract)):
+            assert old not in text, f"{name} still says {old!r}"
+
+    # claim.md Wave 8 writes the handoff and never launches.
+    wave8 = _section(claim, "## Wave 8", "## Final output")
+    assert wave8.startswith("## Wave 8: handoff")
+    assert "handoff-create" in wave8
+    assert "orca agent launch" not in claim
+    assert 'orca_worktree.py" launch --number' not in wave8
+    assert "It never starts an agent" in wave8
+
+    # Contract: Handoff duty order H1..H10.
+    steps = _steps(contract)
+    for n, word in enumerate(STEP_WORDS, start=1):
+        assert word in steps[n][0], f"H{n} is {steps[n][0]!r}, want {word!r}"
+    duty = _duty(contract)
+    assert "run `worker-start --worktree" in steps[8][1]
+    assert "worker-start" in duty
+
+    # H2: hash comparison with the file on disk; mismatch starts nothing.
+    h2 = steps[2][1]
+    assert "Each `inputs` hash must equal the sha256 of the file now on disk" in h2
+    assert re.search(r"hash mismatch.{0,120}nothing starts", h2, re.S)
+
+    # H3: full-submit refusal sits in H3, which is before adopt-create (H6).
+    h3 = steps[3][1]
+    assert re.search(r"`full-submit` is refused here, before `adopt-create`", h3)
+    assert "adopt-create" not in steps[1][1] + steps[2][1] + steps[4][1] + steps[5][1]
+    assert "`adopt-create`" in steps[6][1]
+    assert "full-submit" not in steps[6][1]
+
+    # H7: handoff-mark creates the start intent; pending once per intent.
+    h7 = steps[7][1]
+    assert "`handoff-mark --to start-reserved" in h7
+    assert "creates the start-intent file itself" in h7
+    assert "never called twice for one start intent" in h7
+    assert "never closes a terminal whose handle is unrecorded" in contract
+
+    # Run id comes from Orca.
+    assert "The Run id always comes from Orca" in contract
+
+
+def check_no_src_path(*texts: str) -> None:
+    for text in texts:
+        assert "src/superclaude" not in text
+
+
+def _read() -> tuple[str, str, str]:
+    return (
+        CLAIM.read_text(encoding="utf-8"),
+        SKILL.read_text(encoding="utf-8"),
+        CONTRACT.read_text(encoding="utf-8"),
+    )
+
+
+def test_the_three_files_agree_on_the_coordinator_handoff() -> None:
+    check_texts(*_read())
+
+
+def test_no_installed_file_names_a_src_superclaude_path() -> None:
+    check_no_src_path(*_read())
+
+
+# --- mutation proof: every mutation is applied to an in-memory copy -----------
+
+
+def _sub(text: str, old: str, new: str) -> str:
+    assert old in text, f"mutation anchor missing: {old!r}"
+    return text.replace(old, new, 1)
+
+
+def _swap_lines(text: str, first: str, second: str) -> str:
+    lines = text.split("\n")
+    i = next(k for k, ln in enumerate(lines) if first in ln)
+    j = next(k for k, ln in enumerate(lines) if second in ln)
+    lines[i], lines[j] = lines[j], lines[i]
+    return "\n".join(lines)
+
+
+def _move_full_submit(contract: str) -> str:
+    sentence = (
+        "Level `full-submit` is refused here, before `adopt-create`, with "
+        "`blocked:submit-not-authorized`, so a refusal leaves no adoption row; "
+        "it stays refused until the owner approves amendment A5. "
+    )
+    contract = _sub(contract, sentence, "")
+    return _sub(
+        contract,
+        "only a `created` result allows a start.",
+        "only a `created` result allows a start. " + sentence,
+    )
+
+
+MUTATIONS = {
+    "claim-old-wording": lambda c, s, w: (
+        _sub(c, "The claim starts no agent for them", "The claim launches the agent"),
+        s,
+        w,
+    ),
+    "skill-old-wording": lambda c, s, w: (
+        c,
+        _sub(
+            s,
+            "which starts the one work agent there with `worker-start`",
+            "and launch one agent there",
+        ),
+        w,
+    ),
+    "contract-old-wording": lambda c, s, w: (
+        c,
+        s,
+        _sub(
+            w,
+            "A claim at one of these levels starts no agent",
+            "The coordinator starts a worker only for a `none` claim",
+        ),
+    ),
+    "claim-orca-agent-launch": lambda c, s, w: (
+        _sub(c, "It never starts an agent", "It runs orca agent launch"),
+        s,
+        w,
+    ),
+    "reorder-steps": lambda c, s, w: (
+        c,
+        s,
+        _swap_lines(w, "**H4 Count agents.**", "**H5 Retire the claim session.**"),
+    ),
+    "h2-loses-hash-comparison": lambda c, s, w: (
+        c,
+        s,
+        _sub(
+            w,
+            "Each `inputs` hash must equal the sha256 of the file now on disk",
+            "Each `inputs` hash is recorded",
+        ),
+    ),
+    "full-submit-after-adopt-create": lambda c, s, w: (c, s, _move_full_submit(w)),
+    "h7-loses-intent-creator": lambda c, s, w: (
+        c,
+        s,
+        _sub(w, "creates the start-intent file itself", "may create a file"),
+    ),
+}
+
+
+@pytest.mark.parametrize("name", sorted(MUTATIONS))
+def test_a_mutated_text_fails_the_agreement_check(name: str) -> None:
+    claim, skill, contract = MUTATIONS[name](*_read())
+    with pytest.raises(AssertionError):
+        check_texts(claim, skill, contract)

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
