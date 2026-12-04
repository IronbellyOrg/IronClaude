cf3ef823122363c5e2973a8a05b14130a9b5e272
Review one task for spec compliance.

Task brief: ## Task 4: Add `design_carry` and wire it into `decide`

Depends on: Task 3

Extend `src/superclaude/cli/issue_pipeline/route_floor.py` (requirements FR-27, FR-29, `./source.md` section 4.9). Add `design_carry(parsed) -> tuple[str, ...]`, a pure function of the parsed steps that returns closed words, and call it from `decide` after the floor for any non-stage chain that has a `/sc:design` step (any claim type, not only medium and complex features).

For every `/sc:design` step the function checks:

- `design-output-missing`: the step has no `--output <file>` where `<file>` is one of the three allowed shapes of Task 2 (`.dev/issues/<N>/design-spec.md` with `<N>` a number or the placeholder `<N>`, `.dev/brainstorms/<dir>/design-spec.md`, or the literal placeholder `<brainstorm dir>/design-spec.md`, which contains a space and must be matched as a unit).
- `design-append-missing`: the next numbered step is not the criteria append.
- `design-file-mismatch`: the append's `--to` file (quotes removed) differs from the design step's `--output` file.

`decide` reports the first of the words found as the reason of a `violated` result and lists all in a `problems` field if present. The planning step after the design step is not checked.

Acceptance criteria:
- The default Feature medium and complex rows (`refs/chains.md:12-13`) return no carry problem.
- The same rows with the `--output` token removed give `design-output-missing`; with the append step removed give `design-append-missing`; with a different file in `--to` give `design-file-mismatch`.
- The ninth row of the table in `./source.md` section 4.1 (brainstorm, design with `--output`, workflow, implement, with the append left out) is `violated: design-append-missing`.
- A chain with no `/sc:design` step returns no carry problem; a stage claim is never judged (Task 3 order).

AC ids (source order):
T4.AC1: The default Feature medium and complex rows (`refs/chains.md:12-13`) return no carry problem.
T4.AC2: The same rows with the `--output` token removed give `design-output-missing`; with the append step removed give `design-append-missing`; with a different file in `--to` give `design-file-mismatch`.
T4.AC3: The ninth row of the table in `./source.md` section 4.1 (brainstorm, design with `--output`, workflow, implement, with the append left out) is `violated: design-append-missing`.
T4.AC4: A chain with no `/sc:design` step returns no carry problem; a stage claim is never judged (Task 3 order).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: cf3ef823122363c5e2973a8a05b14130a9b5e272
Diff against the start snapshot: diff --git aa/src/superclaude/cli/issue_pipeline/route_floor.py b/src/superclaude/cli/issue_pipeline/route_floor.py
index 515f22219..a82c6aa59 100644
--- aa/src/superclaude/cli/issue_pipeline/route_floor.py
+++ b/src/superclaude/cli/issue_pipeline/route_floor.py
@@ -27,6 +27,10 @@ NOT_APPLICABLE = "not-applicable"
 MISSING_BRAINSTORM = "missing-brainstorm"
 MISSING_DESIGN = "missing-design"
 ORDER = "order"
+# The closed words of the design carry (``design_carry``).
+DESIGN_OUTPUT_MISSING = "design-output-missing"
+DESIGN_APPEND_MISSING = "design-append-missing"
+DESIGN_FILE_MISMATCH = "design-file-mismatch"
 
 BRAINSTORM = "/sc:brainstorm"
 DESIGN = "/sc:design"
@@ -70,6 +74,15 @@ _APPEND_RE = re.compile(
     + r"))"
 )
 
+# ``--output <design file>`` of a ``/sc:design`` step (the placeholder is matched as a unit).
+_OUTPUT_FILE = re.compile(
+    r"(?:^|\s)--output (?:'(?P<quoted>"
+    + _DESIGN_FILE
+    + r")'|(?P<plain>"
+    + _DESIGN_FILE
+    + r"))(?=\s|$)"
+)
+
 _STEP_SHAPED = re.compile(r"^([0-9]+)([a-z]?)\. ")
 _SPAN = re.compile(r"`([^`]+)`")
 _SUMMARY_TYPE = re.compile(r"^- Type: (feature|bug)(?=\s|$)", re.MULTILINE)
@@ -230,6 +243,42 @@ def _floor_violation(steps: tuple[Step, ...]) -> str | None:
     return None
 
 
+def design_carry(parsed: ParsedSteps) -> tuple[str, ...]:
+    """The closed carry problems of every ``/sc:design`` step (a pure function of the steps).
+
+    A design step must carry ``--output <design file>`` (one of the three allowed shapes)
+    and be followed directly by the criteria append whose ``--to`` names the same file.
+    The planning step after the design step is not checked.
+    """
+    words: list[str] = []
+
+    def add(word: str) -> None:
+        if word not in words:
+            words.append(word)
+
+    steps = parsed.steps
+    for index, step in enumerate(steps):
+        if step.command != DESIGN:
+            continue
+        output = _OUTPUT_FILE.search(step.span)
+        output_file = (
+            (output.group("quoted") or output.group("plain")) if output else None
+        )
+        if output_file is None:
+            add(DESIGN_OUTPUT_MISSING)
+        following = steps[index + 1] if index + 1 < len(steps) else None
+        if following is None or following.command != APPEND:
+            add(DESIGN_APPEND_MISSING)
+        elif output_file is not None:
+            append = _APPEND_RE.fullmatch(following.span)
+            if (
+                append
+                and (append.group("quoted") or append.group("plain")) != output_file
+            ):
+                add(DESIGN_FILE_MISMATCH)
+    return tuple(words)
+
+
 def decide(
     summary_text: str,
     next_steps_text: str,
@@ -241,7 +290,8 @@ def decide(
     Order of judgment: the stage exemption first (a claim whose launch prompt carries a
     rendered stage block is ``not-applicable`` with reason ``stage`` before anything else is
     looked at); then the parse problems, which apply to every non-stage claim; then the
-    floor, when it applies.
+    floor, when it applies; then the design carry, for any chain with a ``/sc:design`` step
+    (any claim type). The first word found is the reason; all words are in ``problems``.
     """
     digest = hashlib.sha256(next_steps_text.encode("utf-8")).hexdigest()
     if stage_of_prompt(launch_prompt_text) is not None:
@@ -253,11 +303,12 @@ def decide(
             VIOLATED, parsed.problems[0], commands, digest, parsed.problems
         )
     facts = read_summary(summary_text)
+    floor_reason = _floor_violation(parsed.steps) if applies(facts) else None
+    found = ((floor_reason,) if floor_reason else ()) + design_carry(parsed)
+    if found:
+        return FloorResult(VIOLATED, found[0], commands, digest, found)
     if not applies(facts):
         return FloorResult(
             NOT_APPLICABLE, "bug" if facts.type == "bug" else "simple", commands, digest
         )
-    reason = _floor_violation(parsed.steps)
-    if reason is not None:
-        return FloorResult(VIOLATED, reason, commands, digest, (reason,))
     return FloorResult(HELD, None, commands, digest)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t4.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t4.py
new file mode 100644
index 000000000..9d641a09e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t4.py
@@ -0,0 +1,125 @@
+"""Task 4 acceptance check: ``design_carry`` and its wiring into ``decide``.
+
+Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t4.py
+"""
+
+import re
+from pathlib import Path
+
+from superclaude.cli.issue_pipeline import route_floor as rf
+
+ROOT = Path(__file__).resolve().parents[6]
+CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"
+FEATURE_COMPLEX = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
+FEATURE_MEDIUM = "- Type: feature\n- Complexity: medium (rubric: `refs/claim.md`)\n"
+BUG = "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n"
+PLACEHOLDER = "<brainstorm dir>/design-spec.md"
+
+
+def cells(row):
+    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
+
+
+rows = {}
+for line in CHAINS.read_text(encoding="utf-8").split("\n"):
+    m = re.match(r"^\| (Feature, (?:medium|complex)) \|", line)
+    if m:
+        rows[m.group(1)] = cells(line)[2].replace("\\|", "|").replace("<br>", "\n")
+assert set(rows) == {"Feature, medium", "Feature, complex"}
+
+
+def carry(text):
+    return rf.design_carry(rf.parse_steps(text))
+
+
+def lines(text):
+    return text.split("\n")
+
+
+# the default rows carry no problem and are held
+for name, summary in (("Feature, medium", FEATURE_MEDIUM), ("Feature, complex", FEATURE_COMPLEX)):
+    text = rows[name]
+    assert carry(text) == (), (name, carry(text))
+    res = rf.decide(summary, text)
+    assert (res.floor, res.reason) == ("held", None), (name, res)
+
+for name, summary in (("Feature, medium", FEATURE_MEDIUM), ("Feature, complex", FEATURE_COMPLEX)):
+    text = rows[name]
+    # --output removed
+    no_output = text.replace(f" --output {PLACEHOLDER}", "")
+    assert no_output != text and carry(no_output) == ("design-output-missing",), carry(no_output)
+    res = rf.decide(summary, no_output)
+    assert (res.floor, res.reason) == ("violated", "design-output-missing"), res
+    # the append step removed (step 3)
+    no_append = "\n".join(ln for ln in lines(text) if not ln.startswith("3. "))
+    assert no_append != text and carry(no_append) == ("design-append-missing",), carry(no_append)
+    res = rf.decide(summary, no_append)
+    assert (res.floor, res.reason) == ("violated", "design-append-missing"), res
+    # a different file in --to
+    other = text.replace(f"--to {PLACEHOLDER}", "--to .dev/issues/12/design-spec.md")
+    assert other != text and carry(other) == ("design-file-mismatch",), carry(other)
+    res = rf.decide(summary, other)
+    assert (res.floor, res.reason) == ("violated", "design-file-mismatch"), res
+    # both the output and the append missing: the first word is the reason, both are listed
+    both = "\n".join(ln for ln in lines(no_output) if not ln.startswith("3. "))
+    res = rf.decide(summary, both)
+    assert res.reason == "design-output-missing", res
+    assert res.problems == ("design-output-missing", "design-append-missing"), res.problems
+print("default rows and the three carry words OK")
+
+# the ninth row of the table of source.md section 4.1: the append left out
+ninth = "\n".join(
+    [
+        '1. `/sc:brainstorm "x" --blind`',
+        f"2. `/sc:design merged-requirements.md --format spec --output {PLACEHOLDER}`",
+        f"3. `/sc:workflow {PLACEHOLDER}`",
+        "4. `/sc:implement <plan path>`",
+    ]
+)
+res = rf.decide(FEATURE_COMPLEX, ninth)
+assert (res.floor, res.reason) == ("violated", "design-append-missing"), res
+
+# every allowed --output shape, quoted or not; a wrong shape is output-missing
+for out in (
+    ".dev/issues/12/design-spec.md",
+    ".dev/issues/<N>/design-spec.md",
+    ".dev/brainstorms/20261202-x.y_z/design-spec.md",
+    PLACEHOLDER,
+    "'.dev/brainstorms/q/design-spec.md'",
+):
+    plain = out.strip("'")
+    text = "\n".join(
+        [
+            f"1. `/sc:design a.md --output {out}`",
+            "2. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
+            f"issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to {out}`",
+        ]
+    )
+    assert carry(text) == (), (out, carry(text))
+    mismatch = text.replace("--to " + out, "--to " + PLACEHOLDER if plain != PLACEHOLDER else "--to .dev/issues/1/design-spec.md")
+    assert carry(mismatch) == ("design-file-mismatch",), (out, carry(mismatch))
+for bad in ("../design-spec.md", ".dev/brainstorms/../design-spec.md", "design-spec.md", "<other>/design-spec.md"):
+    assert carry(f"1. `/sc:design a.md --output {bad}`\n") == ("design-output-missing", "design-append-missing"), bad
+print("--output shapes OK")
+
+# a chain with no /sc:design step has no carry problem; a stage claim is never judged
+assert carry("1. `/sc:workflow x`\n2. `/sc:implement y`\n") == ()
+bad_design = "1. `/sc:brainstorm x`\n2. `/sc:design a.md`\n3. `/sc:workflow x`\n"
+res = rf.decide(FEATURE_COMPLEX, bad_design)
+assert res.reason == "design-output-missing", res
+stage_prompt = "Stage: spec. design only\n"
+res = rf.decide(FEATURE_COMPLEX, bad_design, launch_prompt_text=stage_prompt)
+assert (res.floor, res.reason) == ("not-applicable", "stage"), res
+res = rf.decide(FEATURE_COMPLEX, "1. `/sc:design a.md`\n", launch_prompt_text=stage_prompt)
+assert (res.floor, res.reason) == ("not-applicable", "stage"), res
+# the carry applies to any claim type, a bug included
+res = rf.decide(BUG, "1. `/sc:design a.md`\n2. `/sc:workflow a`\n")
+assert (res.floor, res.reason) == ("violated", "design-output-missing"), res
+res = rf.decide(BUG, "1. `/sc:troubleshoot x`\n2. `/sc:implement y`\n")
+assert (res.floor, res.reason) == ("not-applicable", "bug"), res
+# the floor reason comes first, the carry words follow in problems
+res = rf.decide(FEATURE_COMPLEX, "1. `/sc:design a.md`\n2. `/sc:workflow a`\n")
+assert res.reason == "missing-brainstorm" and res.problems[0] == "missing-brainstorm", res
+assert "design-output-missing" in res.problems
+print("no design step, stage claim, any claim type OK")
+print("ALL TASK 4 CHECKS PASSED")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T4-check.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T4-check.log
new file mode 100644
index 000000000..0b1b21c1d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T4-check.log
@@ -0,0 +1,5 @@
+default rows and the three carry words OK
+--output shapes OK
+no design step, stage claim, any claim type OK
+ALL TASK 4 CHECKS PASSED
+rc=0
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
