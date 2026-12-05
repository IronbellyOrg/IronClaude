ba02cf5edc47b493716f98088caf49c191470a68
Review one task for spec compliance.

Task brief: ## Task 8: Add six standalone tests

Depends on: Task 5, Task 6

Edit `tests/skills/test_worker_contract.py`, in the style of the existing Post-merge tests. Add `test_never_bullet_carries_the_settlement_limit` (the Never bullet contains "release a worker terminal except under the standing order of the Terminal settlement sub-bullet, or on the person's own order that the sub-bullet names (this entry covers only the terminals of issues under the Post-merge finish duty)" (M1), still ends with that entry, and still contains its three pinned phrases), `test_line_446_clause_names_the_standing_order` (the Post-merge finish first line must contain "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04", and that text must end before the string ": every step below"; anchor on that string, not on the first colon, because the line has other colons (B2)), `test_settlement_subbullets_are_indented_and_before_cleanup` (exactly one line starts with two spaces and `- **Terminal settlement.**`, one with `- **Terminal accounting.**`, no line starts with `- **Terminal` at column 0, both inside `_post_merge_block()` before the Cleanup sub-bullet), `test_settlement_vocabulary_is_closed` (the backticked hyphenated tokens of the two sub-bullets are exactly the three marks, the six codes, `by-dispatch` and the state `waiting-on-person`; `other-run` and `shared-handle` count as the two reasons that appear only beside `waiting-on-person`; `no-closeout` and `terminal-asked` occur nowhere in the block), `test_closure_clause_text_is_unchanged` (the Closure clause line keeps its four conditions and its close command, and the Post-merge block does not contain the full command `orca terminal close` of contract line 439; the block does contain the words "terminal close" in the stop, abandon or terminal close sentence, so the assert searches the full command) and `test_closeout_design_records_terminal_settlement` (`docs/designs/issue-closeout-coordinator-route.md` has a section numbered 9 headed "Terminal settlement" and its line 3 still contains "except row F12"). The design's other test, which pins the line "Release, stop, abandon or message a worker or its Dispatch." in `src/superclaude/commands/closeout.md`, is not added, because issue 1209 changes that line and a pin would block it; it is the fifth of the design's six tests, not the sixth.

Acceptance criteria:
- The six tests exist, pass with the wording of Tasks 1 to 5, and each fails when its pinned text is removed from a copy of the contract or design document.
- `test_line_446_clause_names_the_standing_order` fails on a copy of the contract where "under the owner's standing order of 2026-12-04" is removed from line 446 only, with the sub-bullet's copy left in place (B2).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `make lint` and `make verify-sync` pass.

AC ids in source order: T8.AC1, T8.AC2, T8.AC3
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: ba02cf5edc47b493716f98088caf49c191470a68
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 9e70205af..3f64c863a 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5701,3 +5701,205 @@ def test_walkthrough_cases_are_covered_by_phrases(case):
     block = _post_merge_block()
     for phrase in _PM_WALKTHROUGH[case]:
         assert phrase in block, (case, phrase)
+
+
+# --- Terminal settlement under the standing order of 2026-12-04 (issue 771) ---
+
+_NEVER_SETTLEMENT = (
+    "release a worker terminal except under the standing order of the Terminal "
+    "settlement sub-bullet, or on the person's own order that the sub-bullet names "
+    "(this entry covers only the terminals of issues under the Post-merge finish duty)"
+)
+_NEVER_PINNED = (
+    "start closeout or cleanup without the person's yes",
+    "send a not-done instruction with issue text in it",
+    "except the one instruction of the Post-merge finish duty",
+)
+
+
+def _never_carries_settlement_limit(never: str) -> bool:
+    return (
+        _NEVER_SETTLEMENT in never
+        and never.rstrip().endswith(_NEVER_SETTLEMENT + ".")
+        and all(p in never for p in _NEVER_PINNED)
+    )
+
+
+def test_never_bullet_carries_the_settlement_limit():
+    never = _bullet("- **Never:**")
+    assert _never_carries_settlement_limit(never)
+    assert not _never_carries_settlement_limit(never.replace(_NEVER_SETTLEMENT, ""))
+    assert not _never_carries_settlement_limit(never.rstrip() + " Extra.")
+    for pinned in _NEVER_PINNED:
+        assert not _never_carries_settlement_limit(never.replace(pinned, ""))
+
+
+_L446_EXCEPTION = (
+    "except the terminal release of the Terminal settlement sub-bullet, "
+    "under the owner's standing order of 2026-12-04"
+)
+
+
+def _line_446_names_the_order(intro: str) -> bool:
+    # anchor on the second consent clause, not on the first colon: the line has others
+    colon = intro.find(": every step below")
+    pos = intro.find(_L446_EXCEPTION)
+    return pos != -1 and colon != -1 and pos + len(_L446_EXCEPTION) <= colon
+
+
+def test_line_446_clause_names_the_standing_order():
+    intro = _post_merge_block().splitlines()[0]
+    assert intro.startswith("- **Post-merge finish.**")
+    assert _line_446_names_the_order(intro)
+    # the sub-bullet repeats the date, so only the intro line is checked
+    assert "standing order of 2026-12-04" in _post_merge_block()
+    assert not _line_446_names_the_order(intro.replace(_L446_EXCEPTION, ""))
+    assert not _line_446_names_the_order(
+        intro.replace(", under the owner's standing order of 2026-12-04", "")
+    )
+    moved = intro.replace(_L446_EXCEPTION, "").replace(
+        "waits for that yes", "waits for that yes " + _L446_EXCEPTION
+    )
+    assert not _line_446_names_the_order(moved)
+
+
+_SETTLEMENT_LINES = ("  - **Terminal settlement.**", "  - **Terminal accounting.**")
+
+
+def _settlement_subbullets_ok(text: str, block: str) -> bool:
+    lines = block.splitlines()
+    first = [i for i, ln in enumerate(lines) if ln.startswith(_SETTLEMENT_LINES[0])]
+    second = [i for i, ln in enumerate(lines) if ln.startswith(_SETTLEMENT_LINES[1])]
+    cleanup = [i for i, ln in enumerate(lines) if ln.startswith("  - **Cleanup.**")]
+    column_zero = [ln for ln in text.splitlines() if ln.startswith("- **Terminal")]
+    return (
+        len(first) == 1
+        and len(second) == 1
+        and len(cleanup) == 1
+        and not column_zero
+        and first[0] < second[0] < cleanup[0]
+    )
+
+
+def test_settlement_subbullets_are_indented_and_before_cleanup():
+    text = _contract()
+    block = _post_merge_block()
+    assert _settlement_subbullets_ok(text, block)
+    dedented = block.replace(_SETTLEMENT_LINES[0], _SETTLEMENT_LINES[0][2:])
+    assert not _settlement_subbullets_ok(text, dedented)
+    assert not _settlement_subbullets_ok(
+        text + "\n- **Terminal accounting.** stray", block
+    )
+    one, two = (
+        next(ln for ln in block.splitlines() if ln.startswith(p))
+        for p in _SETTLEMENT_LINES
+    )
+    swapped = block.replace(one, "@@").replace(two, one).replace("@@", two)
+    assert not _settlement_subbullets_ok(text, swapped)
+    assert not _settlement_subbullets_ok(text, block.replace(two, ""))
+
+
+_SETTLEMENT_TOKENS = {
+    "terminal-pending",
+    "terminal-released",
+    "terminal-retained",
+    "person-declined",
+    "person-kept",
+    "handback-open",
+    "not-releasable",
+    "release-failed",
+    "identity-uncertain",
+    "by-dispatch",
+    "waiting-on-person",
+    "other-run",
+    "shared-handle",
+}
+
+
+def _settlement_vocabulary_is_closed(block: str) -> bool:
+    text = "\n".join(
+        ln for ln in block.splitlines() if ln.startswith(_SETTLEMENT_LINES)
+    )
+    tokens = set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text))
+    reasons_only_beside_waiting = all(
+        "waiting-on-person" in sentence
+        for sentence in re.split(r"(?<=\.)\s+", text)
+        if "other-run" in sentence or "shared-handle" in sentence
+    )
+    return (
+        tokens == _SETTLEMENT_TOKENS
+        and reasons_only_beside_waiting
+        and "no-closeout" not in block
+        and "terminal-asked" not in block
+    )
+
+
+def test_settlement_vocabulary_is_closed():
+    block = _post_merge_block()
+    assert _settlement_vocabulary_is_closed(block)
+    assert not _settlement_vocabulary_is_closed(block + "\n  - `terminal-asked`")
+    assert not _settlement_vocabulary_is_closed(block + " no-closeout")
+    assert not _settlement_vocabulary_is_closed(
+        block.replace("`identity-uncertain`", "`identity-unknown`")
+    )
+    assert not _settlement_vocabulary_is_closed(
+        block.replace(
+            "`terminal-retained` carries exactly one of the six codes",
+            "`terminal-retained` carries `other-run` and exactly one of the six codes",
+        )
+    )
+
+
+_CLOSE_COMMAND = "orca terminal close"
+
+
+def _closure_clause_is_unchanged(clause: str, block: str) -> bool:
+    return (
+        all(
+            needle in clause
+            for needle in (
+                "only when all four hold",
+                "its handle is recorded in the handoff",
+                "the handle differs from the coordinator's own handle",
+                "the handoff is `handed-off`",
+                "the terminal shows an idle empty prompt on two reads 5 minutes apart",
+                f"`{_CLOSE_COMMAND} --terminal <handle> --tab --json`",
+            )
+        )
+        and _CLOSE_COMMAND not in block
+        and "terminal close" in block
+    )
+
+
+def test_closure_clause_text_is_unchanged():
+    clause = _bullet("- **Closure clause.**")
+    block = _post_merge_block()
+    assert _closure_clause_is_unchanged(clause, block)
+    # the block names "terminal close" only in the sentence that forbids it, never the command
+    assert not _closure_clause_is_unchanged(clause, block + f" {_CLOSE_COMMAND}")
+    assert not _closure_clause_is_unchanged(
+        clause.replace("only when all four hold", "when any hold"), block
+    )
+    assert not _closure_clause_is_unchanged(
+        clause.replace("the handoff is `handed-off`", ""), block
+    )
+
+
+def _design_records_settlement(lines: list) -> bool:
+    return "except row F12" in lines[2] and any(
+        re.match(r"## 9\. Terminal settlement\b", ln) for ln in lines
+    )
+
+
+def test_closeout_design_records_terminal_settlement():
+    lines = (
+        (_REPO / "docs/designs/issue-closeout-coordinator-route.md")
+        .read_text(encoding="utf-8")
+        .splitlines()
+    )
+    assert _design_records_settlement(lines)
+    renamed = [ln.replace("## 9. Terminal settlement", "## 9. Other") for ln in lines]
+    assert not _design_records_settlement(renamed)
+    broken = list(lines)
+    broken[2] = broken[2].replace("except row F12", "except none")
+    assert not _design_records_settlement(broken)


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes no code symbol (markdown, test tables or a design document); Q2b ran on the Grep/Read floor and lists none.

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
