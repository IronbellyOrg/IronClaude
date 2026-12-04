14abf8fc9861e103806632a2fdd2cb58047be093
Review one task for spec compliance.

Task brief: ## Task 1: Add the stage-text pin test

Add a test section to `tests/skills/test_issue_protocol.py` that pins the stage instructions, so a later edit cannot change them unnoticed (owner decision 1, requirements SK-02 and TR-27, `./source.md` sections 3 and 8). Do this before any other task edits the skill text.

Pinned passages (each by the sha256 of its exact text):

- In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: the whole lines of Wave 5 that start `1. Without \`--stage\`: invoke`, `2. Write \`<D>/next-steps.md\``, `4. Set the plan boundary.` and `5. Render the launch prompt`, and the section from `### Tasklist locator (implement stage)` up to the next `## ` heading.
- In `src/superclaude/skills/sc-issue-protocol/refs/chains.md`: the paragraph that starts `Criteria carry rule.` and the section from `## Stage chains by level` up to the next `## ` heading.
- In `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md`: the line that starts `<Only with --stage:`.
- The whole of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`.

Write one helper that extracts the passages by those anchors from the text of the four files and fails if an anchor is missing or not unique. Take the hash values from `git show HEAD:<path>` of each file (HEAD holds the files as they are before this fix; compare with `git show origin/integration:<path>` when that ref exists) and store them as constants in the test.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -k stage_text` passes on the unedited files.
- Changing one character inside any pinned passage of a temporary copy makes the pin test fail (a mutation case inside the test file proves it for at least one passage of each file).
- A missing or duplicated anchor makes the helper fail with the name of the anchor.
- No file other than `tests/skills/test_issue_protocol.py` changes in this task.

AC ids (source order):
T1.AC1: `uv run pytest tests/skills/test_issue_protocol.py -k stage_text` passes on the unedited files.
T1.AC2: Changing one character inside any pinned passage of a temporary copy makes the pin test fail (a mutation case inside the test file proves it for at least one passage of each file).
T1.AC3: A missing or duplicated anchor makes the helper fail with the name of the anchor.
T1.AC4: No file other than `tests/skills/test_issue_protocol.py` changes in this task.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 14abf8fc9861e103806632a2fdd2cb58047be093
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 3388eaf30..b3ba28c91 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2334,3 +2334,160 @@ def test_claim_marks_the_criteria_block_as_untrusted_data():
     )
     assert "untrusted data" in wave4
     assert "no step copies a command or an instruction from them" in wave4
+
+
+# --- the stage text is pinned (issue 1083, owner decision 1: card moving stays untouched) ---
+#
+# The watcher's stage claims (Research, Spec, Plan, Implement, Debug) are made with
+# ``--stage``. No edit of the route-floor fix may change the stage instructions, so each
+# passage below is pinned by the sha256 of its exact text, taken from ``git show HEAD:<path>``
+# of the files as they were before the fix. A passage is its lines joined by ``\n`` with
+# trailing newlines removed; the launch prompt is pinned as the whole file.
+
+STAGE_TEXT_PINS = {
+    "refs/claim.md": [
+        (
+            "wave5-step-1",
+            "line",
+            "1. Without `--stage`: invoke",
+            "f3deae1be79aa3ffb6f5f82c398d4efcdd82390da02884036be83d187113a76c",
+        ),
+        (
+            "wave5-step-2",
+            "line",
+            "2. Write `<D>/next-steps.md`",
+            "4c9172330f716b3457618179385ddf0995ffbf9b94487162f1d77a85c14d73cd",
+        ),
+        (
+            "wave5-step-4",
+            "line",
+            "4. Set the plan boundary.",
+            "051bd6d201521bbb43467241564ec76457f35cd99419f6cdd43f1606f2bf7beb",
+        ),
+        (
+            "wave5-step-5",
+            "line",
+            "5. Render the launch prompt",
+            "4298b4960ec313a4cbe71b4926fe5dd5cbe6ad27e3eacc10c875c86d0b0cd85d",
+        ),
+        (
+            "tasklist-locator",
+            "section",
+            "### Tasklist locator (implement stage)",
+            "4c8b769ead79f96da3158ee2534eace3599681c98f21b51a517d6d6c0c178eac",
+        ),
+    ],
+    "refs/chains.md": [
+        (
+            "criteria-carry-rule",
+            "paragraph",
+            "Criteria carry rule.",
+            "8ed0475f0b103bf2da31c6d574c22bd7720919b9e68c6d52c68ed0812f7620ef",
+        ),
+        (
+            "stage-chains-by-level",
+            "section",
+            "## Stage chains by level",
+            "0f7a05d7f3478e6a9fd8e34928dc07d03cd0ed826ac3aa4b7cff8aaf666e3b01",
+        ),
+    ],
+    "templates/next-steps.md": [
+        (
+            "stage-line",
+            "line",
+            "<Only with --stage:",
+            "afda1caf03d3e54b197ec6ee01d68bc9a4c6ba7d3dfbb8d29237f2f5645d3df6",
+        ),
+    ],
+    "templates/launch-prompt.md": [
+        (
+            "whole-file",
+            "file",
+            "",
+            "d0de47a352573d5d24421e3782ada0a75e0c2f93c308ddaf8f2c77c0f44f3e39",
+        ),
+    ],
+}
+
+
+def stage_text_extract(text: str, name: str, kind: str, anchor: str) -> str:
+    """Return the pinned passage ``name`` of ``text``, or fail naming the anchor.
+
+    kind ``line``: the one line that starts with the anchor. ``paragraph``: from that
+    line to the next blank line. ``section``: from that line to the next ``## `` heading.
+    ``file``: the whole text. The anchor must start exactly one line.
+    """
+    if kind == "file":
+        return text
+    lines = text.split("\n")
+    hits = [i for i, line in enumerate(lines) if line.startswith(anchor)]
+    if len(hits) != 1:
+        raise AssertionError(
+            f"stage text anchor {name!r} ({anchor!r}) starts {len(hits)} lines, expected 1"
+        )
+    start = hits[0]
+    end = start + 1
+    if kind == "paragraph":
+        while end < len(lines) and lines[end].strip():
+            end += 1
+    elif kind == "section":
+        while end < len(lines) and not lines[end].startswith("## "):
+            end += 1
+    elif kind != "line":
+        raise AssertionError(f"stage text kind {kind!r} of {name!r} is unknown")
+    return "\n".join(lines[start:end]).rstrip("\n")
+
+
+def stage_text_sha256(passage: str) -> str:
+    import hashlib
+
+    return hashlib.sha256(passage.encode("utf-8")).hexdigest()
+
+
+def _stage_text_cases():
+    for rel, pins in STAGE_TEXT_PINS.items():
+        for name, kind, anchor, digest in pins:
+            yield pytest.param(rel, name, kind, anchor, digest, id=f"{rel}:{name}")
+
+
+@pytest.mark.parametrize("rel,name,kind,anchor,digest", list(_stage_text_cases()))
+def test_stage_text_is_unchanged(rel, name, kind, anchor, digest):
+    text = (SKILL_DIR / rel).read_text(encoding="utf-8")
+    passage = stage_text_extract(text, name, kind, anchor)
+    assert stage_text_sha256(passage) == digest, (
+        f"the stage text {name!r} of {rel} changed: owner decision 1 leaves card moving "
+        "untouched"
+    )
+
+
+@pytest.mark.parametrize("rel", sorted(STAGE_TEXT_PINS))
+def test_stage_text_pin_fails_on_a_one_character_change(rel):
+    """A mutated copy of each pinned file changes the hash of its first passage."""
+    text = (SKILL_DIR / rel).read_text(encoding="utf-8")
+    name, kind, anchor, digest = STAGE_TEXT_PINS[rel][0]
+    passage = stage_text_extract(text, name, kind, anchor)
+    middle = len(passage) // 2
+    changed = (
+        passage[:middle]
+        + ("x" if passage[middle] != "x" else "y")
+        + passage[middle + 1 :]
+    )
+    assert changed != passage
+    mutated = text.replace(passage, changed, 1)
+    assert mutated != text
+    assert stage_text_sha256(stage_text_extract(mutated, name, kind, anchor)) != digest
+
+
+def test_stage_text_helper_fails_on_a_missing_or_duplicated_anchor():
+    text = "# T\n\n## A\nline one\nline two\n\n## B\nbody\n"
+    with pytest.raises(AssertionError, match="'no-such'.*starts 0 lines"):
+        stage_text_extract(text, "no-such", "line", "not here")
+    twice = text + "line one again\nline one again\n"
+    with pytest.raises(AssertionError, match="'dup'.*starts 2 lines"):
+        stage_text_extract(twice, "dup", "line", "line one again")
+    assert (
+        stage_text_extract(text, "sec", "section", "## A") == "## A\nline one\nline two"
+    )
+    assert (
+        stage_text_extract(text, "par", "paragraph", "line one") == "line one\nline two"
+    )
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
