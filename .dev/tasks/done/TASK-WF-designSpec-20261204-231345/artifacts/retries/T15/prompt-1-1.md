998f9e5baf8574d09cc61dc3d438e33e250698e0
Review one task for spec compliance.

Task brief: ## Task 15: Add the marker-coverage scan test

Source section 4.1 and 4.2 (U2-R1, DD-7). Create `tests/skills/test_turn_end_marker.py` that imports `MARKER` from `superclaude.cli.sweep.asks`, scans `src/superclaude/skills/**/*.md` and `src/superclaude/commands/**/*.md` (not `src/superclaude/core/`), and applies `PAUSE_PATTERNS` (the D4 pattern plus `wait for explicit user sign-?off`, `reply \*\*yes\*\*`, `awaiting user`, `stop and ask`; case-insensitive, kept as data at the top). For each hit the window is the markdown block holding it plus the next 8 non-blank lines; the hit passes when the window holds `MARKER` or `AskUserQuestion`; fenced code is not skipped. Add an `EXEMPT` dict keyed by `(repo-relative path, normalized hit line text)` with a non-empty reason; the test fails on an empty reason and on a stale entry. Failure text lists `path:line` and the matched phrase. Run the scan once on this tree and list every first-run hit in `EXEMPT` with the reason "pending the skill fix of Task 16", so the test is green before Task 16 starts and Task 16 removes those entries as it fixes the branches.

Acceptance criteria:
T15.AC1: The six mutation fixtures of source section 4.2 run on tmp files and behave as listed: marker in its own block passes; marker 40 lines away fails; `AskUserQuestion` in the window passes; empty-reason `EXEMPT` entry errors; stale `EXEMPT` entry errors; a hit inside a fenced block with no exemption fails.
T15.AC2: On this tree the test passes with every first-run hit listed in `EXEMPT` with the reason "pending the skill fix of Task 16", and the hits are printed sorted so Task 16 can classify them.
T15.AC3: `uv run pytest tests/skills/test_turn_end_marker.py -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 998f9e5baf8574d09cc61dc3d438e33e250698e0
Diff against the start snapshot: 
diff --git a/tests/skills/test_turn_end_marker.py b/tests/skills/test_turn_end_marker.py
new file mode 100644
index 000000000..bc1c07d7e
--- /dev/null
+++ b/tests/skills/test_turn_end_marker.py
@@ -0,0 +1,334 @@
+"""A skill or command that ends a turn on a person must end it with a `DECISION NEEDED:` line.
+
+The sweep detects an ask in three shapes only: a line that starts exactly ``MARKER``, an
+``AskUserQuestion`` with no result, and a Bash ``orchestration ask`` (``sweep/asks.py``). A skill
+that pauses in plain prose is invisible to it, so a person is never told the session waits
+(WC-20, issue 1142, U2).
+
+The scan reads ``src/superclaude/skills/**/*.md`` and ``src/superclaude/commands/**/*.md`` (the
+core docs define the contract and are not turn-ending instructions). Every line that matches a
+pause pattern is a hit. A hit passes when its window, the markdown block that holds it plus the
+next ``WINDOW_AFTER`` non-blank lines, holds ``MARKER`` or ``AskUserQuestion``. A marker elsewhere
+in the file does not count, and fenced code is not skipped: a pause text inside a template is
+exempted by name in ``EXEMPT``, never ignored by form.
+"""
+
+from __future__ import annotations
+
+import re
+from dataclasses import dataclass
+from pathlib import Path
+
+from superclaude.cli.sweep.asks import MARKER
+
+REPO = Path(__file__).resolve().parents[2]
+SCAN_ROOTS = ("src/superclaude/skills", "src/superclaude/commands")
+WINDOW_AFTER = 8
+CASE_A = "AskUserQuestion"  # the sweep already detects a selection ask
+
+# Kept as data: the D4 pattern, then four narrow additions (the wide union is mostly noise).
+PAUSE_PATTERNS = (
+    re.compile(
+        r"wait (for|on) (the )?(user|approval|confirmation|response|person|owner)"
+        r"|until the (user|owner|person) (approves|confirms|answers)"
+        r"|approve the plan",
+        re.IGNORECASE,
+    ),
+    re.compile(r"wait for explicit user sign-?off", re.IGNORECASE),
+    re.compile(r"reply \*\*yes\*\*", re.IGNORECASE),
+    re.compile(r"awaiting user", re.IGNORECASE),
+    re.compile(r"stop and ask", re.IGNORECASE),
+)
+
+PENDING = "pending the skill fix of Task 16"
+
+# `(repo-relative path, normalized hit line text)` -> why the hit is allowed without a marker in its
+# window. A line number would break on every edit, so the text is the key. An empty reason and an
+# entry that no longer matches any hit both fail the test.
+EXEMPT: dict[tuple[str, str], str] = {
+    (
+        "src/superclaude/commands/coordinator.md",
+        "- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/ccsession-tag/README.md",
+        "> Do not change any file outside `~/.claude/`. Stop and ask me if a step fails.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-auggie-review-protocol/SKILL.md",
+        "- **Phase D (execution)**: Wait for explicit user sign-off, then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-brainstorm-protocol/SKILL.md",
+        "- Present batch via chat. Wait for user response if `--interactive`; otherwise auto-proceed using best-available context.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-cli-eval-protocol/SKILL.md",
+        "- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-coordinator-protocol/SKILL.md",
+        "| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-coordinator-protocol/SKILL.md",
+        "- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-git-protocol/refs/submodule.md",
+        "| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-implement-protocol/refs/commit-step.md",
+        "**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
+        '- `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner\'s Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step of its chain and stops after the last step (after implementation when the chain reaches Implement; a Research or Debug chain is a single step)." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."',
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md",
+        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md",
+        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md",
+        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md",
+        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
+    ): PENDING,
+    (
+        "src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md",
+        '- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually."',
+    ): PENDING,
+}
+
+_ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")
+
+
+@dataclass(frozen=True)
+class Hit:
+    path: str
+    line: int  # 1-based
+    text: str  # the normalized hit line
+    phrase: str  # what matched
+    passes: bool  # the window holds MARKER or AskUserQuestion
+
+
+def normalize(line: str) -> str:
+    return " ".join(line.split())
+
+
+def _is_row(line: str) -> bool:
+    return line.lstrip().startswith("|")
+
+
+def window_of(lines: list[str], at: int) -> str:
+    """The block that holds ``lines[at]`` plus the next ``WINDOW_AFTER`` non-blank lines.
+
+    A block is a table row, a list item with its indented continuation lines, or a paragraph."""
+    if _is_row(lines[at]):
+        start = end = at
+    else:
+        start = at
+        while (
+            start > 0
+            and lines[start].strip()
+            and not _ITEM.match(lines[start])
+            and lines[start - 1].strip()
+            and not _is_row(lines[start - 1])
+        ):
+            start -= 1
+        end = at
+        while (
+            end + 1 < len(lines)
+            and lines[end + 1].strip()
+            and not _ITEM.match(lines[end + 1])
+            and not _is_row(lines[end + 1])
+        ):
+            end += 1
+    after, seen = [], 0
+    for line in lines[end + 1 :]:
+        after.append(line)
+        seen += bool(line.strip())
+        if seen >= WINDOW_AFTER:
+            break
+    return "\n".join(lines[start : end + 1] + after)
+
+
+def scan(root: Path = REPO) -> list[Hit]:
+    """Every pause-pattern hit under the scan roots of ``root``, sorted by path and line."""
+    hits: list[Hit] = []
+    for sub in SCAN_ROOTS:
+        for path in sorted((root / sub).rglob("*.md")):
+            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
+            rel = path.relative_to(root).as_posix()
+            for index, line in enumerate(lines):
+                match = next((m for p in PAUSE_PATTERNS if (m := p.search(line))), None)
+                if match is None:
+                    continue
+                window = window_of(lines, index)
+                hits.append(
+                    Hit(
+                        rel,
+                        index + 1,
+                        normalize(line),
+                        match.group(0),
+                        MARKER in window or CASE_A in window,
+                    )
+                )
+    return sorted(hits, key=lambda h: (h.path, h.line))
+
+
+def problems(hits: list[Hit], exempt: dict[tuple[str, str], str]) -> list[str]:
+    """Failure lines: an unlisted hit without a marker, an empty reason, a stale exemption."""
+    found = []
+    keys = {(h.path, h.text) for h in hits}
+    for key, reason in exempt.items():
+        if not reason or not reason.strip():
+            found.append(f"EXEMPT entry has an empty reason: {key[0]}: {key[1]!r}")
+        if key not in keys:
+            found.append(
+                f"stale EXEMPT entry (no hit matches it): {key[0]}: {key[1]!r}"
+            )
+    for hit in hits:
+        if not hit.passes and (hit.path, hit.text) not in exempt:
+            found.append(
+                f"{hit.path}:{hit.line}: pause {hit.phrase!r} with no {MARKER!r} in its window"
+            )
+    return found
+
+
+def test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt(capsys):
+    hits = scan()
+    with capsys.disabled():
+        print()  # the sorted hits, so a fix can classify each one
+        for hit in hits:
+            state = (
+                "ok"
+                if hit.passes
+                else "EXEMPT"
+                if (hit.path, hit.text) in EXEMPT
+                else "FAIL"
+            )
+            print(f"{state:6} {hit.path}:{hit.line}: {hit.phrase!r}")
+    assert problems(hits, EXEMPT) == []
+
+
+# --- mutation fixtures: tmp files only, no repo file is touched ---------------------------------
+
+
+def write_skill(tmp_path: Path, text: str, name: str = "x") -> Path:
+    path = tmp_path / "src/superclaude/skills" / name / "SKILL.md"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+    return path
+
+
+PAUSE = "Wait for the user to approve before you go on."
+
+
+def test_a_pause_with_the_marker_instruction_in_its_own_block_passes(tmp_path):
+    write_skill(
+        tmp_path,
+        f"# Step\n\n{PAUSE} End the message with one line that starts exactly "
+        f"`{MARKER}` and the question.\n",
+    )
+    hits = scan(tmp_path)
+    assert len(hits) == 1 and hits[0].passes
+    assert problems(hits, {}) == []
+
+
+def test_a_marker_sentence_forty_lines_away_does_not_cover_the_pause(tmp_path):
+    filler = "\n".join(f"Filler line {n} about something else." for n in range(40))
+    write_skill(
+        tmp_path,
+        f"# Step\n\n{PAUSE}\n\n{filler}\n\nEnd the message with `{MARKER}` and the question.\n",
+    )
+    hits = scan(tmp_path)
+    assert len(hits) == 1 and not hits[0].passes
+    assert problems(hits, {}) == [
+        f"src/superclaude/skills/x/SKILL.md:3: pause {hits[0].phrase!r} with no {MARKER!r} in its window"
+    ]
+
+
+def test_a_marker_in_the_next_eight_non_blank_lines_covers_the_pause(tmp_path):
+    near = "\n".join(f"- point {n}" for n in range(7))
+    write_skill(tmp_path, f"{PAUSE}\n\n{near}\n- end with `{MARKER}`\n")
+    assert scan(tmp_path)[0].passes
+    far = "\n".join(f"- point {n}" for n in range(8))
+    write_skill(tmp_path, f"{PAUSE}\n\n{far}\n- end with `{MARKER}`\n", name="y")
+    assert [h.passes for h in scan(tmp_path)] == [
+        True,
+        False,
+    ]  # x passes, y is one too far
+
+
+def test_a_pause_that_uses_ask_user_question_in_its_window_passes(tmp_path):
+    write_skill(tmp_path, f"{PAUSE} Use the AskUserQuestion tool with the options.\n")
+    hits = scan(tmp_path)
+    assert hits[0].passes and problems(hits, {}) == []
+
+
+def test_an_exempt_entry_with_an_empty_reason_is_an_error(tmp_path):
+    write_skill(tmp_path, f"{PAUSE}\n")
+    hit = scan(tmp_path)[0]
+    key = (hit.path, hit.text)
+    assert problems([hit], {key: "a real reason"}) == []
+    assert problems([hit], {key: ""}) == [
+        f"EXEMPT entry has an empty reason: {key[0]}: {key[1]!r}"
+    ]
+    assert problems([hit], {key: "   "})[0].startswith(
+        "EXEMPT entry has an empty reason"
+    )
+
+
+def test_a_stale_exempt_entry_is_an_error(tmp_path):
+    write_skill(tmp_path, f"{PAUSE} End with `{MARKER}`.\n")
+    stale = {
+        ("src/superclaude/skills/x/SKILL.md", "a line that is gone"): "was a pause"
+    }
+    assert problems(scan(tmp_path), stale) == [
+        "stale EXEMPT entry (no hit matches it): src/superclaude/skills/x/SKILL.md: "
+        "'a line that is gone'"
+    ]
+
+
+def test_a_hit_inside_a_fenced_block_with_no_exemption_fails(tmp_path):
+    write_skill(tmp_path, f"# Template\n\n```text\n{PAUSE}\n```\n")
+    hits = scan(tmp_path)
+    assert len(hits) == 1 and not hits[0].passes  # the fence is not skipped
+    assert problems(hits, {}) != []
+    key = (hits[0].path, hits[0].text)
+    assert problems(hits, {key: "template text for a person-facing prompt"}) == []
+
+
+def test_a_table_row_and_a_list_item_are_blocks_of_their_own(tmp_path):
+    write_skill(
+        tmp_path,
+        f"| step | rule |\n| --- | --- |\n| 1 | {PAUSE} |\n| 2 | end with `{MARKER}` |\n",
+    )
+    assert scan(tmp_path)[0].passes  # the next rows are inside the 8 non-blank lines
+    write_skill(
+        tmp_path,
+        f"- {PAUSE}\n  continued here, then `{MARKER}` in the same item.\n- next item\n",
+        name="y",
+    )
+    assert all(h.passes for h in scan(tmp_path))
+
+
+def test_the_scan_reads_skills_and_commands_and_never_the_core_docs(tmp_path):
+    for sub in ("skills/a", "commands/sc", "core"):
+        folder = tmp_path / "src/superclaude" / sub
+        folder.mkdir(parents=True)
+        (folder / "doc.md").write_text(f"{PAUSE}\n", encoding="utf-8")
+    assert {h.path.split("/")[2] for h in scan(tmp_path)} == {"skills", "commands"}
+
+
+def test_the_marker_constant_is_the_one_the_sweep_detects():
+    assert MARKER == "DECISION NEEDED:"


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): New file only (tests/skills/test_turn_end_marker.py); it reads src/superclaude/skills and commands markdown but changes none. It imports MARKER from superclaude.cli.sweep.asks (unchanged). 15 first-run hits are exempt with the reason 'pending the skill fix of Task 16'; the one hit that passes (launch-prompt.md:35) has no exemption. The sorted hits print with capsys.disabled so the list shows with plain pytest.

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
