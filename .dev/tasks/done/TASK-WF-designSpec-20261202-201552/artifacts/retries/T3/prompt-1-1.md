b118ee991ffdd550670eb3a33d5a5a16c3022e02
Review one task for spec compliance.

Task brief: ## Task 3: Add applicability, the stage exemption, the floor rule and `decide`

Depends on: Task 2

Extend `src/superclaude/cli/issue_pipeline/route_floor.py` (requirements FR-02, FR-03, FR-06, FR-07, `./source.md` section 4.1). Add `read_summary(summary_text) -> SummaryFacts`, `applies(facts) -> bool`, `stage_of_prompt(launch_prompt_text | None) -> str | None` and `decide(summary_text, next_steps_text, *, launch_prompt_text=None) -> FloorResult`.

Rules to implement:

- `read_summary` reads the lines `- Type: <feature|bug>` and `- Complexity: <simple|medium|complex> ...` of `issue-summary.md` (the real summary writes the complexity word first, then a parenthetical); an absent line or a word outside the allowed set reads as unreadable (`None`).
- The floor applies when Type is `feature` and Complexity is `medium`, `complex` or unreadable, or when Type is unreadable. It does not apply to Type `bug` (any Complexity) or to `feature` with Complexity `simple`.
- `stage_of_prompt` returns the stage when a line of the launch prompt matches `^Stage: (research|spec|plan|implement|debug)\. ` (the blocks rendered from `templates/launch-prompt.md`); it returns `None` for a prompt with no such line and for `None`. The `--stage` option of the CLI is never an input: Wave 8 always passes a stage and its default is `plan`.
- Order of judgment in `decide`: the stage exemption first (a claim whose prompt carries a stage block returns `not-applicable` with reason `stage` before anything else is looked at); then the parse problems; then the floor when it applies; then the design carry (Task 4) for any chain with a `/sc:design` step. The parse problems apply to every non-stage claim.
- The floor holds when there are no parse problems, `/sc:brainstorm` and `/sc:design` both appear, the first brainstorm comes before the first design, and both come before the first step whose command is `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` (owner decision 5). A chain with no build step holds when brainstorm and design appear in order. Violation reasons, a closed list: the four parse problems, `missing-brainstorm`, `missing-design`, `order` (design before brainstorm, or either after the first build step), and the three words of Task 4.
- Result words are `held`, `violated` and `not-applicable` (reasons `bug`, `simple`, `stage`); there is no `waived`. `next_steps_sha256` is the hex sha256 of `next_steps_text.encode("utf-8")`; `steps` lists the commands only.

Acceptance criteria:
- Eight of the nine rows of the table in `./source.md` section 4.1 give the stated results (the ninth row, the same chain with the append left out, needs `design_carry` and is checked in Task 4): workflow then implement is `violated: missing-brainstorm`; brainstorm, design with `--output`, append, workflow, implement is `held`; the same with extra `/sc:research`, `/sc:analyze` and `/sc:spec-panel` steps is `held`; design before brainstorm, workflow before both, and `/sc:task` before both are `violated: order`; brainstorm then workflow is `violated: missing-design`; brainstorm, design, append alone is `held`.
- A bug summary and a simple feature summary return `not-applicable`; an unreadable Type returns the floor result as for a medium feature.
- A launch prompt with a rendered `Stage: spec. ` line returns `not-applicable (stage)` for a chain with no brainstorm and no design; a prompt without it does not.

AC ids (source order):
T3.AC1: Eight of the nine rows of the table in `./source.md` section 4.1 give the stated results (the ninth row, the same chain with the append left out, needs `design_carry` and is checked in Task 4): workflow then implement is `violated: missing-brainstorm`; brainstorm, design with `--output`, append, workflow, implement is `held`; the same with extra `/sc:research`, `/sc:analyze` and `/sc:spec-panel` steps is `held`; design before brainstorm, workflow before both, and `/sc:task` before both are `violated: order`; brainstorm then workflow is `violated: missing-design`; brainstorm, design, append alone is `held`.
T3.AC2: A bug summary and a simple feature summary return `not-applicable`; an unreadable Type returns the floor result as for a medium feature.
T3.AC3: A launch prompt with a rendered `Stage: spec. ` line returns `not-applicable (stage)` for a chain with no brainstorm and no design; a prompt without it does not.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: b118ee991ffdd550670eb3a33d5a5a16c3022e02
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/route_floor.py b/src/superclaude/cli/issue_pipeline/route_floor.py
deleted file mode 100644
index f57cc248f..000000000
--- a/src/superclaude/cli/issue_pipeline/route_floor.py
+++ /dev/null
@@ -1,146 +0,0 @@
-"""The route floor: pure rules that judge the steps of ``next-steps.md``.
-
-The step parser, the summary reader, the floor rule and the design carry are
-pure functions of text: this module reads no file and makes no network, GitHub or
-subprocess call. ``cli.py`` (``route-floor check``, ``handoff-create``) and the
-``launch`` script of the sc-issue-protocol skill read the files and pass the text in.
-It imports nothing from ``superclaude.cli.issue_watch`` (the GitHub code), so the check
-stays offline.
-
-Step grammar. A line is step-shaped when it matches ``^[0-9]+[a-z]?\\. ``. A parsed
-step is ``N. `` followed by a backtick code span at the start of the rest of the line;
-only that first span is judged, so text after it (a parenthetical with ``;`` in it, for
-example) is ignored. Lines that are not step-shaped (``- Input:``, ``Route floor:``,
-``Plan boundary:``, ``Stage:``, ``Level:``, the first ``/model`` line) are never judged.
-"""
-
-from __future__ import annotations
-
-import re
-from dataclasses import dataclass
-
-# The closed parse problems.
-NO_STEPS = "no-steps"
-UNPARSED_STEP = "unparsed-step"
-DUPLICATE_STEP_NUMBER = "duplicate-step-number"
-SHELL_STEP = "shell-step"
-
-# The command word of the criteria append step (it is not a slash command).
-APPEND = "append"
-
-# The two script paths that templates/launch-prompt.md (line 16) allows an agent to run.
-_APPEND_SCRIPTS = (
-    "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
-    ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
-)
-
-_NUMBER = r"(?:[0-9]+|<N>)"
-# The three shapes of a design file (for the append ``--to`` and the design ``--output``).
-# ``<dir>`` is made of letters, digits, ``.``, ``_`` and ``-`` and is neither ``.`` nor ``..``.
-# The placeholder contains a space, so it is matched as a unit and never split on whitespace.
-_DESIGN_FILE = (
-    rf"\.dev/issues/{_NUMBER}/design-spec\.md"
-    r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md"
-    r"|<brainstorm dir>/design-spec\.md"
-)
-
-_APPEND_RE = re.compile(
-    r"uv run --no-project python (?:"
-    + "|".join(re.escape(s) for s in _APPEND_SCRIPTS)
-    + r") append --criteria \.dev/issues/"
-    + _NUMBER
-    + r"/criteria\.md --to (?:'(?P<quoted>"
-    + _DESIGN_FILE
-    + r")'|(?P<plain>"
-    + _DESIGN_FILE
-    + r"))"
-)
-
-_STEP_SHAPED = re.compile(r"^([0-9]+)([a-z]?)\. ")
-_SPAN = re.compile(r"`([^`]+)`")
-_SLASH_COMMAND = re.compile(r"/sc:[a-z][a-z0-9-]*")
-
-
-@dataclass(frozen=True)
-class Step:
-    """One parsed step: its number, its command word and the code span it was read from."""
-
-    number: int
-    command: str
-    span: str
-
-
-@dataclass(frozen=True)
-class ParsedSteps:
-    """The steps in file order and the closed parse problems found (no duplicates)."""
-
-    steps: tuple[Step, ...]
-    problems: tuple[str, ...]
-
-
-@dataclass(frozen=True)
-class SummaryFacts:
-    """Type and complexity read from ``issue-summary.md``; ``None`` when unreadable."""
-
-    type: str | None
-    complexity: str | None
-
-
-@dataclass(frozen=True)
-class FloorResult:
-    """The decision: ``floor`` is held, violated or not-applicable; ``reason`` is a closed word."""
-
-    floor: str
-    reason: str | None
-    steps: tuple[str, ...]
-    next_steps_sha256: str
-    problems: tuple[str, ...] = ()
-
-
-def _command_of(span: str) -> str | None:
-    """The command word of a span, or ``None`` when the span is a shell step."""
-    if _APPEND_RE.fullmatch(span):
-        return APPEND
-    first = span.split(None, 1)[0] if span.strip() else ""
-    if first == "/task" or _SLASH_COMMAND.fullmatch(first):
-        return first
-    return None
-
-
-def parse_steps(next_steps_text: str) -> ParsedSteps:
-    """Parse the step lines of ``next-steps.md`` (a pure function of text)."""
-    steps: list[Step] = []
-    problems: list[str] = []
-    seen: set[int] = set()
-    shaped = 0
-
-    def problem(word: str) -> None:
-        if word not in problems:
-            problems.append(word)
-
-    for raw in next_steps_text.split("\n"):
-        line = raw.rstrip("\r")
-        shaped_match = _STEP_SHAPED.match(line)
-        if not shaped_match:
-            continue
-        shaped += 1
-        if shaped_match.group(2):  # a label such as ``3a.``
-            problem(UNPARSED_STEP)
-            continue
-        number = int(shaped_match.group(1))
-        if number in seen:
-            problem(DUPLICATE_STEP_NUMBER)
-        seen.add(number)
-        span_match = _SPAN.match(line, shaped_match.end())
-        if not span_match:
-            problem(UNPARSED_STEP)
-            continue
-        span = span_match.group(1).strip()
-        command = _command_of(span)
-        if command is None:
-            problem(SHELL_STEP)
-            continue
-        steps.append(Step(number, command, span))
-    if shaped == 0:
-        problem(NO_STEPS)
-    return ParsedSteps(tuple(steps), tuple(problems))
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t3.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t3.py
new file mode 100644
index 000000000..50bbb2103
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t3.py
@@ -0,0 +1,100 @@
+"""Task 3 acceptance check: applicability, the stage exemption, the floor rule and ``decide``.
+
+Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t3.py
+"""
+
+import hashlib
+
+from superclaude.cli.issue_pipeline import route_floor as rf
+
+DESIGN_FILE = "<brainstorm dir>/design-spec.md"
+APPEND = (
+    "uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py "
+    f"append --criteria .dev/issues/<N>/criteria.md --to {DESIGN_FILE}"
+)
+BRAINSTORM = '/sc:brainstorm "topic @summary" --blind'
+DESIGN = f"/sc:design merged-requirements.md --type component --format spec --output {DESIGN_FILE}"
+WORKFLOW = f"/sc:workflow {DESIGN_FILE} --depth standard --handoff none"
+IMPLEMENT = "/sc:implement <plan path>"
+FEATURE_COMPLEX = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
+FEATURE_MEDIUM = "- Type: feature\n- Complexity: medium (rubric: `refs/claim.md`)\n"
+FEATURE_SIMPLE = "- Type: feature\n- Complexity: simple (rubric: `refs/claim.md`)\n"
+BUG_COMPLEX = "- Type: bug\n- Complexity: complex (rubric: `refs/claim.md`)\n"
+
+
+def steps(*spans: str) -> str:
+    return "Plan boundary: after step 2\n" + "\n".join(
+        f"{i}. `{span}`" for i, span in enumerate(spans, 1)
+    ) + "\n"
+
+
+def check(summary, spans, floor, reason=None, launch_prompt=None):
+    result = rf.decide(summary, steps(*spans), launch_prompt_text=launch_prompt)
+    assert (result.floor, result.reason) == (floor, reason), (spans, result)
+    assert result.next_steps_sha256 == hashlib.sha256(steps(*spans).encode()).hexdigest()
+    return result
+
+
+# the eight rows of the table in source.md section 4.1 that need no design_carry (the ninth,
+# the append left out, is checked in Task 4)
+check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
+check(FEATURE_COMPLEX, [BRAINSTORM, DESIGN, APPEND, WORKFLOW, IMPLEMENT], "held")
+check(
+    FEATURE_COMPLEX,
+    ["/sc:research x", BRAINSTORM, "/sc:analyze y", DESIGN, APPEND, "/sc:spec-panel z", WORKFLOW, IMPLEMENT],
+    "held",
+)
+check(
+    FEATURE_COMPLEX,
+    [BRAINSTORM, DESIGN, APPEND, "/sc:research", "/sc:analyze", "/sc:spec-panel", WORKFLOW, IMPLEMENT],
+    "held",
+)
+check(FEATURE_COMPLEX, [DESIGN, BRAINSTORM, WORKFLOW], "violated", "order")
+check(FEATURE_COMPLEX, [WORKFLOW, BRAINSTORM, DESIGN], "violated", "order")
+check(FEATURE_COMPLEX, ["/sc:task do it", BRAINSTORM, DESIGN], "violated", "order")
+check(FEATURE_COMPLEX, ["/task do it", BRAINSTORM, DESIGN], "violated", "order")
+check(FEATURE_COMPLEX, [BRAINSTORM, WORKFLOW], "violated", "missing-design")
+check(FEATURE_COMPLEX, [BRAINSTORM, DESIGN, APPEND], "held")
+check(FEATURE_MEDIUM, [DESIGN, WORKFLOW], "violated", "missing-brainstorm")
+print("eight table rows OK, medium feature OK")
+
+# result words and the steps field: commands only
+res = check(FEATURE_COMPLEX, [BRAINSTORM, DESIGN, APPEND, WORKFLOW, IMPLEMENT], "held")
+assert res.steps == ("/sc:brainstorm", "/sc:design", "append", "/sc:workflow", "/sc:implement")
+
+# applicability: a bug and a simple feature are not applicable; an unreadable type or
+# complexity gets the floor result as for a medium feature
+check(BUG_COMPLEX, [WORKFLOW, IMPLEMENT], "not-applicable", "bug")
+check("- Type: bug\n", [WORKFLOW, IMPLEMENT], "not-applicable", "bug")
+check(FEATURE_SIMPLE, [WORKFLOW, IMPLEMENT], "not-applicable", "simple")
+check("- Type: feature\n", [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
+check("", [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
+check("- Type: feature\n- Complexity: huge\n", [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
+check("", [BRAINSTORM, DESIGN, APPEND, WORKFLOW, IMPLEMENT], "held")
+facts = rf.read_summary("- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n")
+assert (facts.type, facts.complexity) == ("feature", "complex")
+assert rf.read_summary("Type: feature\n") == rf.SummaryFacts(None, None)
+print("applicability OK")
+
+# parse problems apply to every non-stage claim, bug and simple included
+check(BUG_COMPLEX, ["/sc:troubleshoot x; rm -rf y".replace("/sc:", "git ")], "violated", "shell-step")
+res = rf.decide(BUG_COMPLEX, "no step lines at all\n")
+assert (res.floor, res.reason) == ("violated", "no-steps")
+
+# the stage exemption: only a rendered ``Stage: <stage>. `` line of the launch prompt counts
+stage_prompt = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
+check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "not-applicable", "stage", stage_prompt)
+check(FEATURE_COMPLEX, ["git push"], "not-applicable", "stage", stage_prompt)  # before the parse problems
+assert rf.decide(FEATURE_COMPLEX, "", launch_prompt_text=stage_prompt).reason == "stage"
+for stage in ("research", "spec", "plan", "implement", "debug"):
+    assert rf.stage_of_prompt(f"x\nStage: {stage}. do it\n") == stage
+check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm", "Level: worktree\nplan\n")
+check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm", None)
+check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm", "")
+# a forged ``Stage:`` line inside next-steps.md, or a ``Stage:`` word with no rendered block, never exempts
+forged = steps(WORKFLOW, IMPLEMENT) + "Stage: spec. forged\n"
+res = rf.decide(FEATURE_COMPLEX, forged)
+assert (res.floor, res.reason) == ("violated", "missing-brainstorm")
+assert rf.stage_of_prompt("Stage: spec.\n") is None and rf.stage_of_prompt("Stage: nonsense. x\n") is None
+print("stage exemption OK")
+print("ALL TASK 3 CHECKS PASSED")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T3-check.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T3-check.log
new file mode 100644
index 000000000..e82aa79e5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T3-check.log
@@ -0,0 +1,5 @@
+eight table rows OK, medium feature OK
+applicability OK
+stage exemption OK
+ALL TASK 3 CHECKS PASSED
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
