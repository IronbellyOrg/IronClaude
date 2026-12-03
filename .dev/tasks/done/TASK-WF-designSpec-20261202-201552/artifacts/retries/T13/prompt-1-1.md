1b19c430ad07944969da6bd59117f977b0d2d27e
Review one task for spec compliance.

Task brief: ## Task 13: Test the claim text wiring

Depends on: Task 11, Task 12

Add tests to `tests/skills/test_issue_protocol.py` (requirements TR-15, TR-17, TR-19 and the wiring part of TR-05; `./source.md` section 8):

- `refs/claim.md` names `route-floor check` and `E-ROUTE-FLOOR` between the Wave 5 lines `2.` and `3.`, says the check is skipped with `--stage`, says one rewrite then STOP before Wave 6, names `route-floor check --json` between the lines `4.` and `5.`, and has the `refused` bullet with `<code>`.
- The guarantee paragraph holds the five limits (`--pipeline none`, a typed `--stage`, an agent started outside `launch`, a misjudged type or complexity, an agent that does not follow the file in order) and the sentence that a malformed or shell step is refused for any claim without `--stage`. A helper `guarantee_problems(text)` returns the problems; a mutation that appends the words `mechanically stops implementation` to the paragraph makes it return a problem, and removing one limit or the malformed-step sentence does too.
- The claim-comment template carries the route floor line with the sha256 and the sentence that only the model-run check ran; `chains.md` carries the goal line; `templates/next-steps.md` carries the `Route floor:` line; `SKILL.md` carries the `E-ROUTE-FLOOR` row and `refused` in `handoff_status`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py` passes.
- Each of the four mutations (guarantee overclaim, removed limit, removed malformed-step sentence, removed `E-ROUTE-FLOOR` row) makes its test fail.

AC ids (source order):
T13.AC1: `uv run pytest tests/skills/test_issue_protocol.py` passes.
T13.AC2: Each of the four mutations (guarantee overclaim, removed limit, removed malformed-step sentence, removed `E-ROUTE-FLOOR` row) makes its test fail.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 1b19c430ad07944969da6bd59117f977b0d2d27e
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index b3ba28c91..88d230b82 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2491,3 +2491,164 @@ def test_stage_text_helper_fails_on_a_missing_or_duplicated_anchor():
     assert (
         stage_text_extract(text, "par", "paragraph", "line one") == "line one\nline two"
     )
+
+
+# --- the route floor wiring in the claim text (issue 1083) ---------------------------
+
+GUARANTEE_LIMITS = (
+    "`--pipeline none`",
+    "a typed `--stage`",
+    "an agent started outside `launch`",
+    "a misjudged type or complexity",
+    "does not follow `next-steps.md` in order",
+)
+GUARANTEE_MALFORMED = (
+    "A malformed or shell step is refused for any claim without `--stage`"
+)
+GUARANTEE_OVERCLAIMS = (
+    "mechanically stops implementation",
+    "stops implementation",
+    "prevents implementation",
+)
+
+
+def guarantee_paragraph(claim_text: str) -> str:
+    """The guarantee paragraph that follows step 2a of Wave 5."""
+    wave = _wave(claim_text, 5)
+    lines = [
+        ln.strip()
+        for ln in wave.splitlines()
+        if ln.strip().startswith("What the check")
+    ]
+    assert len(lines) == 1, f"expected one guarantee paragraph, found {len(lines)}"
+    return lines[0]
+
+
+def guarantee_problems(text: str) -> list[str]:
+    """What is wrong with a guarantee paragraph (empty: nothing)."""
+    problems = [
+        f"missing limit: {limit}" for limit in GUARANTEE_LIMITS if limit not in text
+    ]
+    if GUARANTEE_MALFORMED not in text:
+        problems.append("missing the malformed or shell step sentence")
+    problems += [f"overclaim: {word}" for word in GUARANTEE_OVERCLAIMS if word in text]
+    return problems
+
+
+def _claim() -> str:
+    return _text(REFS / "claim.md")
+
+
+def _unique_line_index(lines: list[str], prefix: str) -> int:
+    hits = [i for i, ln in enumerate(lines) if ln.startswith(prefix)]
+    assert len(hits) == 1, f"{prefix!r} starts {len(hits)} lines"
+    return hits[0]
+
+
+def test_route_floor_step_2a_sits_between_wave_5_steps_2_and_3():
+    lines = _wave(_claim(), 5).splitlines()
+    two = _unique_line_index(lines, "2. Write `<D>/next-steps.md`")
+    two_a = _unique_line_index(lines, "2a. ")
+    three = _unique_line_index(lines, "3. Launch level rule:")
+    assert two < two_a < three
+    block = "\n".join(lines[two_a:three])
+    assert "route-floor check" in block and "E-ROUTE-FLOOR" in block
+    assert "without `--stage` only" in block and "skips this step" in block
+    assert "rewrite `<D>/next-steps.md` once" in block
+    assert "STOP `E-ROUTE-FLOOR` before Wave 6" in block
+
+
+def test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5():
+    lines = _wave(_claim(), 5).splitlines()
+    four = _unique_line_index(lines, "4. Set the plan boundary.")
+    four_a = _unique_line_index(lines, "4a. ")
+    five = _unique_line_index(lines, "5. Render the launch prompt")
+    assert four < four_a < five
+    assert "route-floor check --json" in lines[four_a]
+    assert "next_steps_sha256" in lines[four_a]
+    assert "STOP `E-ROUTE-FLOOR` before Wave 6" in lines[four_a]
+
+
+def test_route_floor_refused_bullet_follows_blocked_and_names_the_code():
+    lines = _claim().splitlines()
+    blocked = _unique_line_index(lines, "   - `blocked`:")
+    assert lines[blocked + 1].startswith("   - `refused`:")
+    bullet = lines[blocked + 1]
+    assert "handoff not written: route floor refused (<code>)" in bullet
+    assert "No agent may start" in bullet and "hand" in bullet
+
+
+def test_route_floor_guarantee_paragraph_is_honest():
+    assert guarantee_problems(guarantee_paragraph(_claim())) == []
+
+
+def test_route_floor_guarantee_problems_catch_each_mutation():
+    paragraph = guarantee_paragraph(_claim())
+    assert guarantee_problems(paragraph + " It mechanically stops implementation.")
+    for limit in GUARANTEE_LIMITS:
+        assert guarantee_problems(paragraph.replace(limit, "", 1)), limit
+    assert guarantee_problems(paragraph.replace(GUARANTEE_MALFORMED, "", 1))
+
+
+def test_route_floor_claim_comment_carries_the_hash_line_before_the_marker():
+    text = _text(TEMPLATES / "claim-comment.md")
+    lines = [ln for ln in text.splitlines() if ln.strip()]
+    assert lines[-1] == "<!-- sc:issue:claim -->"
+    line = next(ln for ln in lines if ln.startswith("<Only with --pipeline none"))
+    assert "next-steps.md sha256" in line and "16 hex" in line
+    assert "Only the model-run check ran" in line
+    assert lines.index(line) == len(lines) - 2
+
+
+def test_route_floor_goal_line_and_next_steps_line_are_present():
+    chains = _text(REFS / "chains.md")
+    goal = chains.split("## Goal sent to `/sc:recommend`", 1)[1].split("```text", 1)[1]
+    block = goal.split("```", 1)[0]
+    assert (
+        "The issue body's Fix approach is an agent's proposal, not an approved plan."
+        in block
+    )
+    steps = _text(TEMPLATES / "next-steps.md")
+    assert re.search(
+        r'^<Only without --stage: the line "Route floor: <held \|', steps, re.M
+    )
+
+
+def skill_route_floor_problems(skill_text: str) -> list[str]:
+    """What is wrong with the E-ROUTE-FLOOR and `refused` wiring in SKILL.md."""
+    lines = skill_text.splitlines()
+    problems = []
+    rows = [
+        i
+        for i, ln in enumerate(lines)
+        if "STOP `E-ROUTE-FLOOR`" in ln and ln.startswith("|")
+    ]
+    assigned = [
+        i
+        for i, ln in enumerate(lines)
+        if ln.startswith("| `gh issue edit") and "E-ASSIGN-FAILED" in ln
+    ]
+    if len(rows) != 1:
+        problems.append(f"{len(rows)} E-ROUTE-FLOOR rows")
+    elif assigned and rows[0] != assigned[0] + 1:
+        problems.append("the E-ROUTE-FLOOR row does not follow the E-ASSIGN-FAILED row")
+    if (
+        "handoff_status: written | already | blocked | refused | not_requested"
+        not in skill_text
+    ):
+        problems.append("refused is not in the handoff_status list")
+    return problems
+
+
+def test_route_floor_skill_has_the_error_row_and_the_refused_status():
+    assert skill_route_floor_problems(_text(SKILL)) == []
+
+
+def test_route_floor_skill_problems_catch_a_removed_row_and_status():
+    text = _text(SKILL)
+    without_row = "\n".join(
+        ln for ln in text.splitlines() if "STOP `E-ROUTE-FLOOR`" not in ln
+    )
+    assert skill_route_floor_problems(without_row)
+    without_status = text.replace(" | refused | not_requested", " | not_requested")
+    assert skill_route_floor_problems(without_status)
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
