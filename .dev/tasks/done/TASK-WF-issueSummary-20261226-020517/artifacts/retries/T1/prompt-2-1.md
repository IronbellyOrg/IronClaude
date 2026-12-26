ffd9a7e91e2747345bd0a038b12f3845fa38e834
Review one task for spec compliance.

Task brief: 
## Task 1: Add the agreement check and the no-issue name form to the guide policy test

Covers: REQ-1418007

Edit only `tests/core/test_how_we_work_worktree_policy.py`. Read the whole file first; it holds the test-only name checker `branch_errors` (five callers, all in this file), the phrase list `_KEY_PHRASES`, `_section()` and the 500-word cap. Keep every existing test and every existing parameter case unchanged.

Add four things:

- No-issue form in the checker. `branch_errors` also accepts `<login>/<words>`: a login as today, one slash, then words made of lowercase letters and digits joined by single hyphens, at most 24 characters in all, no run of 2 to 4 digits in the words or the login. Add accepted cases (`clayphi/fix-release-prep`, `ironbelly/prep-notes`, `clayphi/eval-race`) and rejected cases (`clayphi/fix_release`, `clayphi/Fix-prep`, `clayphi/prep-6-4-2026`, `clayphi/a-name-that-is-far-too-long`, `no-login-words`, `clayphi/`). Every case of `test_checker_accepts` and `test_checker_rejects` that exists today keeps its result; in particular `clayphi/issue-0289`, `clayphi/issue-289-` and `a/issue-1-x/y` stay rejected.
- New entries in `_KEY_PHRASES`, each of which the existing tests then require exactly once in the guide section: `release-prep-<date>-<time>`, `post-release-vX.Y.Z`, `promote-<sha7>`, `auto/upstream/`, `<login>/<words>`, `own rule comes first`, `never refused`.
- One function `agreement_errors(read)`, where `read` maps a repo-relative path to its text, returning a list of plain-word errors. It checks three things. Pointers: each of these files contains both `HOW-WE-WORK.md` and `Worktrees and branches`: `CLAUDE.md`, `docs/developer-guide/contributing-code.md`, `docs/developer-guide/documentation-index.md`, `docs/developer-guide/git-standards-protocols.md`, `docs/developer-guide/release-procedure.md`, `src/superclaude/core/RULES.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-git-protocol/refs/branch.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`, `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`. Retired prefixes: none of `CLAUDE.md`, `docs/developer-guide/contributing-code.md`, `docs/developer-guide/documentation-index.md`, `src/superclaude/core/RULES.md`, `src/superclaude/commands/git.md`, `src/superclaude/commands/pr-submit.md` matches the pattern for a prescribed old prefix (`feature/*`, `fix/*`, `docs/*`, or a branch argument that starts with `feature/`, `fix/` or `docs/` right after `-b`, `-c`, `create`, `switch`, `--head` or `origin`); the word `feature/domain` in `RULES.md` line 117 and paths such as `docs/developer-guide/` must not match. Repeated rule: each fragment that `CLAUDE.md` repeats from the guide (`<login>/issue-<N>[-<words>]`, `at most 24 characters`, `no spaces`, `--name issue-<N>-<words>`, `never stop on it`, `run of 2 to 4 digits`) is present both in the `CLAUDE.md` worktree section and in the guide section.
- Tests for it: one test asserts `agreement_errors` returns an empty list for the files on disk; one parametrized negative test feeds it a reader that changes one thing (removes the pointer from `src/superclaude/skills/sc-git-protocol/refs/branch.md`; replaces `at most 24 characters` by `at most 30 characters` in `CLAUDE.md` only; appends `git checkout -b feature/x` to `src/superclaude/core/RULES.md`) and asserts that the returned list names the changed file.

Then run `uv run pytest tests/core/test_how_we_work_worktree_policy.py -q` and save the full output to `./artifacts/t1-prechange.log`. This run is expected to fail: it is the recorded failure on the instructions as they stand before Tasks 2 to 9.

Acceptance criteria:
- `tests/core/test_how_we_work_worktree_policy.py` holds `agreement_errors`, its positive test and its three negative cases, the seven new `_KEY_PHRASES` entries and the new accepted and rejected no-issue names; no existing test, case or assertion was removed or loosened, and the word cap is still 500.
- `./artifacts/t1-prechange.log` shows the on-disk agreement test and the new key-phrase cases failing, while the three negative cases, every checker case (old and new) and the budget cases pass.
- No file other than this test file and `./artifacts/t1-prechange.log` changed.

AC ids: the bullets under "Acceptance criteria:" are T1.AC1, T1.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

Global constraints: 
- One plan, one pull request, as small as the issue allows. Instruction text, documentation and tests only: no new runtime validator, no script change, no change to `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `scripts/worktree_cleanup.py`, `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` or anything under `src/superclaude/skills/sc-release-pipeline-protocol/`.
- No refusal anywhere for a naming mismatch: a name that breaks the rule gets a warning only, with no automatic rename and no extra approval step. Existing refusals (protected name, existing name, unsafe characters, head binding) stay word for word.
- The guide section is at 499 of the 500 words that `tests/core/test_how_we_work_worktree_policy.py` allows. Room is made by the wording trims Task 2 lists; never raise the limit, and keep every phrase of `_KEY_PHRASES` exactly once in the section.
- Never weaken or delete an existing assertion to get a pass. If a test that pins existing wording cannot pass with the new text, stop and report it. The one written exception is in Task 7: the whole-file checksum of the launch-prompt template in `tests/skills/test_issue_protocol.py` is refreshed, because any added sentence changes it; nothing else of that test changes.
- `CLAUDE.md`: only lines 128 and 132 change. No line of the section "### Parallel Development with Git Worktrees" (it starts at line 139 and holds the **Names** bullet at line 155) changes, because `tests/core/test_project_claude_md_absolute_rules.py` pins that section with a checksum that only the owner of issue 769 may refresh. The same test caps the file at 18846 bytes; it is 18785 bytes today.
- That **Names** bullet of `CLAUDE.md` says "Two exceptions, as in the guide". To keep it true, the guide's new list of other branch kinds is headed "Also allowed as named", never "exceptions", and the word "exception" is not added to the guide section. Other files call such a name an exception to the work-branch form and say that the guide section lists it under "Also allowed as named".
- Plugin copies are updated in the same task as their source, byte for byte: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `plugins/superclaude/commands/git.md`, `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`, `plugins/superclaude/core/RULES.md`.
- Never hand-edit or stage anything under `.claude/`; development copies are refreshed only with `make sync-dev`.
- Installed primitives (files under `src/superclaude/commands`, `skills`, `core`) name the guide by its installed path `~/.claude/HOW-WE-WORK.md`, never by a `src/superclaude/...` path. `CLAUDE.md` and files under `docs/` may keep the repository path.
- The pointer, wherever a task adds one, contains both the file name `HOW-WE-WORK.md` and the section name `Worktrees and branches`; the agreement test of Task 1 looks for exactly these two strings in each listed file.
- Decisions already taken by the coordinator (recorded in `.dev/issues/1418/decisions.md`): other projects use their own branch naming rule first and the guide's rule only where they state none; work with no issue is named `<login>/<words>` under the same limits; `auto/upstream/...` is listed in as few words as possible; `release-prep-<date>-<time>`, `post-release-vX.Y.Z` and `promote-<sha7>` are listed and the tools that create them are not changed; a child worktree keeps the name the tool generates, listed with no invented form; the one line of `docs/developer-guide/documentation-index.md` that states the old prefixes is corrected although the issue's file list does not name it.
- Create no GitHub issue, post nothing and rename no existing branch. Follow-ups are written into the pull request text by the session that submits, not by a task. That session also writes two statements into the pull request text: nothing in this repository creates an `auto/upstream/...` branch today; `docs/developer-guide/documentation-index.md` is a file outside the issue's list (review finding F7).
- While building, run only the test files a task names. Three checks sit outside the tasks, each with a named owner: the full test run, `make lint` and the formatting check `scripts/ruff.sh format --check src/ tests/` (the command of `.github/workflows/test.yml`) are run by the submitting session in its regression gate before the commit; the review of the whole diff is the final independent review that `/sc:implement` runs after the last task.

Start sha: ffd9a7e91e2747345bd0a038b12f3845fa38e834
Diff against the start snapshot: 
diff --git a/tests/core/test_how_we_work_worktree_policy.py b/tests/core/test_how_we_work_worktree_policy.py
index 89a29b6e4..ddae3e618 100644
--- a/tests/core/test_how_we_work_worktree_policy.py
+++ b/tests/core/test_how_we_work_worktree_policy.py
@@ -25,13 +25,35 @@ _BRANCH_RE = re.compile(
     r"^([A-Za-z0-9]+(-[A-Za-z0-9]+)*/)?issue-[1-9][0-9]*(-[a-z0-9]+)*$"
 )
 _ISSUE_PART_RE = re.compile(r"issue-[1-9][0-9]*")
+# Work with no issue: `<login>/<words>`. The login is required here, and words that
+# start with `issue-<digit>` are a (possibly broken) issue form, never this one.
+_NO_ISSUE_RE = re.compile(
+    r"^[A-Za-z0-9]+(-[A-Za-z0-9]+)*/(?!issue-[0-9])[a-z0-9]+(-[a-z0-9]+)*$"
+)
 _MAX_LENGTH = 24
 
 
+def _no_issue_errors(branch: str) -> list[str]:
+    """Reasons a `<login>/<words>` name breaks the rule (same limits as the issue form)."""
+    login, _, words = branch.partition("/")
+    errors = []
+    if len(branch) > _MAX_LENGTH:
+        errors.append(f"{len(branch)} characters, at most {_MAX_LENGTH}")
+    if _NUMBER_RUN.search(words):
+        errors.append("the words hold a run of 2 to 4 digits that cleanup reads")
+    if _NUMBER_RUN.search(login):
+        errors.append("the login holds a run of 2 to 4 digits that cleanup reads")
+    return errors
+
+
 def branch_errors(branch: str) -> list[str]:
     """Reasons a branch name breaks the rule; an empty list means it is valid."""
     if not _BRANCH_RE.match(branch):
-        return ["does not match [<login>/]issue-<N>[-<words>], no spaces"]
+        if _NO_ISSUE_RE.match(branch):
+            return _no_issue_errors(branch)
+        return [
+            "does not match [<login>/]issue-<N>[-<words>] or <login>/<words>, no spaces"
+        ]
     login, _, rest = branch.rpartition("/")  # login is "" when the name has none
     issue_part = _ISSUE_PART_RE.match(rest).group(0)
     words = rest[len(issue_part) :]
@@ -76,6 +98,10 @@ def max_words_length(login: str, digits: int) -> int:
         "issue-289",  # 9
         "averylonglogin/issue-289",  # 24
         "abcdefghijklmno/issue-289",  # 25; the bare form over 24 is kept
+        "clayphi/fix-release-prep",  # 24; work with no issue: <login>/<words>
+        "ironbelly/prep-notes",  # 20; no issue
+        "clayphi/eval-race",  # 17; no issue
+        "clayphi/issue-tracker",  # 21; no issue: words may start with `issue-`
     ],
 )
 def test_checker_accepts(branch):
@@ -101,6 +127,12 @@ def test_checker_accepts(branch):
         "issue-0289",  # leading zero, no login
         "averylonglogin1/issue-289-x",  # 27; the words do not fit
         "issue-289-more-words-here",  # 25; no login, ordinary words over the limit
+        "clayphi/fix_release",  # no issue: an underscore in the words
+        "clayphi/Fix-prep",  # no issue: an upper-case letter in the words
+        "clayphi/prep-6-4-2026",  # no issue: a 4 digit run in the words
+        "clayphi/a-name-that-is-far-too-long",  # no issue: 35 characters
+        "no-login-words",  # no issue: the login is required
+        "clayphi/",  # no words
     ],
 )
 def test_checker_rejects(branch):
@@ -180,6 +212,13 @@ _KEY_PHRASES = [
     "own `.dev/` notes",
     "issue 881",
     "the coordinator may, after the person's yes",
+    "release-prep-<date>-<time>",
+    "post-release-vX.Y.Z",
+    "promote-<sha7>",
+    "auto/upstream/",
+    "<login>/<words>",
+    "own rule comes first",
+    "never refused",
 ]
 
 
@@ -255,6 +294,123 @@ def test_pointer_names_the_section():
     assert "item 4 of issue 289" not in rows[0]
 
 
+# Agreement between the guide section and the files that repeat or point to it.
+_GUIDE_PATH = "src/superclaude/core/HOW-WE-WORK.md"
+_CLAUDE_MD_HEADING = "### Parallel Development with Git Worktrees"
+# Each of these files names the guide file and its section.
+_POINTER_FILES = [
+    "CLAUDE.md",
+    "docs/developer-guide/contributing-code.md",
+    "docs/developer-guide/documentation-index.md",
+    "docs/developer-guide/git-standards-protocols.md",
+    "docs/developer-guide/release-procedure.md",
+    "src/superclaude/core/RULES.md",
+    "src/superclaude/core/WORKER-CONTRACT.md",
+    "src/superclaude/skills/sc-git-protocol/refs/branch.md",
+    "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md",
+    "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
+    "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md",
+    "src/superclaude/skills/sc-release-prep-protocol/SKILL.md",
+    "src/superclaude/skills/sc-post-release-protocol/SKILL.md",
+    "src/superclaude/skills/sc-release-testing-protocol/refs/promote.md",
+    "src/superclaude/skills/sc-release-testing-protocol/refs/fix.md",
+    "src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md",
+]
+_POINTER_STRINGS = ("HOW-WE-WORK.md", "Worktrees and branches")
+# None of these files prescribes one of the retired branch prefixes.
+_NO_OLD_PREFIX_FILES = [
+    "CLAUDE.md",
+    "docs/developer-guide/contributing-code.md",
+    "docs/developer-guide/documentation-index.md",
+    "src/superclaude/core/RULES.md",
+    "src/superclaude/commands/git.md",
+    "src/superclaude/commands/pr-submit.md",
+]
+# `feature/*`, or a branch argument that starts with an old prefix. Plain words such
+# as `feature/domain` and paths such as `docs/developer-guide/` do not match.
+_OLD_PREFIX_RE = re.compile(
+    r"\b(?:feature|fix|docs)/\*"
+    r"|(?:(?<![\w-])-[bc]|\bcreate|\bswitch|--head|\borigin)\s+(?:feature|fix|docs)/"
+)
+# What `CLAUDE.md` repeats from the guide section, word for word.
+_REPEATED_FRAGMENTS = [
+    "<login>/issue-<N>[-<words>]",
+    "at most 24 characters",
+    "no spaces",
+    "--name issue-<N>-<words>",
+    "never stop on it",
+    "run of 2 to 4 digits",
+]
+
+
+def _slice(text: str, heading: str) -> str:
+    """The text from a heading line up to the next line that starts with `## `."""
+    lines = text.splitlines()
+    if heading not in lines:
+        return ""
+    start = lines.index(heading)
+    end = next(
+        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
+        len(lines),
+    )
+    return "\n".join(lines[start:end])
+
+
+def agreement_errors(read) -> list[str]:
+    """Plain-word errors; `read` maps a repo-relative path to that file's text."""
+    errors = []
+    for path in _POINTER_FILES:
+        text = read(path)
+        for needle in _POINTER_STRINGS:
+            if needle not in text:
+                errors.append(f"{path}: does not name {needle!r}")
+    for path in _NO_OLD_PREFIX_FILES:
+        found = _OLD_PREFIX_RE.search(read(path))
+        if found:
+            errors.append(f"{path}: prescribes an old prefix: {found.group(0)!r}")
+    sections = {
+        "CLAUDE.md": _slice(read("CLAUDE.md"), _CLAUDE_MD_HEADING),
+        _GUIDE_PATH: _slice(read(_GUIDE_PATH), _SECTION_HEADING),
+    }
+    for path, section in sections.items():
+        for fragment in _REPEATED_FRAGMENTS:
+            if fragment not in section:
+                errors.append(f"{path}: the naming section lacks {fragment!r}")
+    return errors
+
+
+def _read_repo(path: str) -> str:
+    return (_REPO / path).read_text(encoding="utf-8")
+
+
+def test_instruction_files_agree_with_the_guide():
+    assert agreement_errors(_read_repo) == []
+
+
+_BRANCH_REF = "src/superclaude/skills/sc-git-protocol/refs/branch.md"
+_RULES = "src/superclaude/core/RULES.md"
+
+
+@pytest.mark.parametrize(
+    ("path", "change"),
+    [
+        (_BRANCH_REF, lambda text: text.replace("HOW-WE-WORK.md", "")),
+        (
+            "CLAUDE.md",
+            lambda text: text.replace("at most 24 characters", "at most 30 characters"),
+        ),
+        (_RULES, lambda text: text + "\ngit checkout -b feature/x\n"),
+    ],
+    ids=["pointer-removed", "repeated-rule-drifts", "old-prefix-returns"],
+)
+def test_agreement_check_names_the_changed_file(path, change):
+    def read(name: str) -> str:
+        text = _read_repo(name)
+        return change(text) if name == path else text
+
+    assert any(error.startswith(f"{path}:") for error in agreement_errors(read))
+
+
 _S12_INTRO = (
     "<p>Both rules are settled. The worktree rule is the left card and the guide "
     'section "Worktrees and branches"; the contributing rule is the right card, '

Untracked evidence file this task wrote (package artifact, not in git diff; read it at this path): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517/artifacts/t1-prechange.log (381 lines; its last line is the pytest summary).

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed function branch_errors that are not in the diff: none (a text search of every Python file of the repository found it only in this test file).

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/core/test_how_we_work_worktree_policy.py b/tests/core/test_how_we_work_worktree_policy.py
index 6d90665d3..ddae3e618 100644
--- a/tests/core/test_how_we_work_worktree_policy.py
+++ b/tests/core/test_how_we_work_worktree_policy.py
@@ -26,9 +26,9 @@ _BRANCH_RE = re.compile(
 )
 _ISSUE_PART_RE = re.compile(r"issue-[1-9][0-9]*")
 # Work with no issue: `<login>/<words>`. The login is required here, and words that
-# start with `issue-` belong to the issue form above, never to this one.
+# start with `issue-<digit>` are a (possibly broken) issue form, never this one.
 _NO_ISSUE_RE = re.compile(
-    r"^[A-Za-z0-9]+(-[A-Za-z0-9]+)*/(?!issue-)[a-z0-9]+(-[a-z0-9]+)*$"
+    r"^[A-Za-z0-9]+(-[A-Za-z0-9]+)*/(?!issue-[0-9])[a-z0-9]+(-[a-z0-9]+)*$"
 )
 _MAX_LENGTH = 24
 
@@ -101,6 +101,7 @@ def max_words_length(login: str, digits: int) -> int:
         "clayphi/fix-release-prep",  # 24; work with no issue: <login>/<words>
         "ironbelly/prep-notes",  # 20; no issue
         "clayphi/eval-race",  # 17; no issue
+        "clayphi/issue-tracker",  # 21; no issue: words may start with `issue-`
     ],
 )
 def test_checker_accepts(branch):

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=tests/core/test_how_we_work_worktree_policy.py:31 anchor=tests/core/test_how_we_work_worktree_policy.py:25 anchor="`branch_errors` also accepts `<login>/<words>`: a login as today, one slash, then words made of lowercase letters and digits joined by single hyphens" chk=n,y,n,y family=no-issue-form-narrowed fix=change the lookahead `(?!issue-)` to `(?!issue-\d)`, correct the comment at lines 28-29 to match, and add `clayphi/issue-tracker` to the accepted cases covers="then words made of lowercase letters and digits joined by single hyphens, at most 24 characters in all, no run of 2 to 4 digits" first=A1 origin=new: The checker rejects valid no-issue names such as `clayphi/issue-tracker` and `clayphi/issue-cleanup` (I called it to check), and its message says they do not fit `<login>/<words>`. The comment says such words belong to the issue form, but that form requires a number. No existing rejected case needs the wider exclusion.

Saved-probe re-check hit locations (may be empty): tests/core/test_how_we_work_worktree_policy.py lines 28, 30, 31, 52, 101, 102, 103, 104, 117, 130, 131, 132, 133, 134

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
