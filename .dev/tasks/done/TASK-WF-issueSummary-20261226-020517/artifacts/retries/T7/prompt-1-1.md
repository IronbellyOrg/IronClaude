a01b6f58e83eac9126ce222fc7f3de18d7e8868c
Review one task for spec compliance.

Task brief: 
## Task 7: Point the issue claim instructions and the rendered launch prompt to the rule

Depends on: Task 2

Covers: REQ-1418004

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_orca_worktree.py`. Do not edit `scripts/orca_worktree.py`.

- `refs/claim.md`, section "## Wave 7: worktree" (lines 164-170): add one sentence saying that the worktree the script creates is named `issue-<N>`, which is the claim launcher's name that `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", keeps as it stands, and that the claim never renames it and a later claim reuses it.
- `templates/launch-prompt.md`: add one new paragraph of its own to `block:common`, between the `Secrets:` paragraph (line 30) and the stage-start paragraph (line 32), so that every level and stage renders it. It is not inside the stage-start paragraph, not inside the `block:planfull` paragraph (line 70) and not inside the `block:submit` step list, whose push step at line 55 is pinned word for word by `tests/skills/test_launch_prompt_handoff.py` line 70 and by `tests/skills/test_worker_contract.py`. The paragraph, on one line: the branch of this worktree keeps the name it was created with; the naming rule is `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches"; a name that breaks it is a warning for the report, never a reason to stop, and the agent does not rename a branch that is already pushed.
- `tests/skills/test_issue_protocol.py`, the written exception of the Constraints: in `STAGE_TEXT_PINS`, entry `templates/launch-prompt.md`, `whole-file` (digest at line 2840, today `ba3185192ab3aeb288c43269e75c66524f336f9723d5870d4fc610b6fd362705`), replace the digest by the sha256 of the edited template (`sha256sum src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`) and add a comment above it in the form of the comments at lines 2821 to 2839: issue 1418 added the branch-name paragraph to the common block; the card-moving text (the `stage.md` clause) is unchanged; the previous digest, written out. Change nothing else in this file: no other pin, no test body.
- `tests/skills/test_launch_prompt_handoff.py`: add one parametrized test over the levels and stages the file already uses that renders the prompt with `_render` and asserts that the rendered text has exactly one line that holds both `HOW-WE-WORK.md` and `Worktrees and branches`.
- `tests/skills/test_issue_orca_worktree.py`: add one assertion that `refs/claim.md` holds the pointer and the words `issue-<N>` in the Wave 7 section. The existing tests of the create name and the reuse lookup stay unchanged.

Acceptance criteria:
- A prompt rendered for every level (`worktree`, `full`, with and without submit) contains the pointer paragraph; the push step, the secrets line, the marker rule, the claimed-session sentence and the two paragraphs that mention `stage.md` (template lines 32 and 70 before the edit) are byte-identical to before.
- `git diff -- tests/skills/test_issue_protocol.py` shows only the replaced digest and the added comment lines, and the comment names the previous digest.
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` passes, including the new rendered-prompt test; apart from that one digest no existing assertion changed.
- `git diff --stat` shows no change to `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:55

AC ids: the bullets under "Acceptance criteria:" are T7.AC1, T7.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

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

Start sha: a01b6f58e83eac9126ce222fc7f3de18d7e8868c
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index a92d3ad06..367b81e7b 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -167,6 +167,8 @@ Does not run at level none (`--pipeline none`, or `--prepare` with no `--pipelin
 
 `uv run --no-project python "<skill base>/scripts/orca_worktree.py" worktree --repo <R> --number <N> --base origin/<B> --source <D>`
 
+The worktree the script creates is named `issue-<N>`: the claim launcher's name, which `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", keeps as it stands. The claim never renames it, and a later claim reuses it.
+
 Read the one JSON object it prints: `status` (`created`, `reused` or `failed`), `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files` and `tracked_known`. Every failure is a warning, never a STOP: the assignment and the comments cannot be undone, so the claim `status` stays `success`. The script copies `<D>` into `<wt>/.dev/issues/<N>/` (it never copies `worktree.json` or `launch-result.json`) and writes `<D>/worktree.json`. The skill itself runs no `git worktree` command and no other `orca` command here. The create carries no agent flag (the copy and the pending record must come before the agent starts), so Orca opens one plain first tab: for a newly created worktree the script closes it itself after a successful copy, with `orca terminal list --worktree path:<wt> --json` and then `orca terminal close --terminal <handle> --tab --json`, only when exactly one terminal without an agent is listed and the create reply reports no setup and no default tabs. A reused worktree gets no `terminal` call. When it cannot close the tab it adds `W-FIRST-TAB-LEFT`, which never changes `status`. Remedy lines of the worktree warning codes (printed in the final output below):
 
 | Code | Remedy line |
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index 2fd75268e..f9ab82ffd 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -29,6 +29,8 @@ Ruling halt: when `/sc:implement` stops for a Ruling (`E-HALT-QA` or `E-NO-RULIN
 
 Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 
+Branch name: the branch of this worktree keeps the name it was created with. The naming rule is `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches"; a name that breaks it is a warning for your report, never a reason to stop, and you never rename a branch that is already pushed.
+
 At the start of every stage, including a stage a person tells you in this session to begin, first, if `.dev/issues/<N>/result.md` exists, rename it to `result.done` when its `pull_request:` line holds a number, and delete it otherwise; then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
 
 <!-- block:worktree -->
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 9163fdda0..d578820d6 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2568,6 +2568,14 @@ def test_ir4_pipeline_none_never_reaches_the_preflight(
     assert "Runs only when the claim is not at level none" in claim
 
 
+def test_claim_wave7_points_to_the_naming_rule() -> None:
+    # Issue 1418: the launcher's `issue-<N>` name is the one the guide keeps.
+    claim = (SCRIPT.parents[1] / "refs/claim.md").read_text()
+    wave7 = claim.split("\n## Wave 7: worktree", 1)[1].split("\n## ", 1)[0]
+    assert "~/.claude/HOW-WE-WORK.md" in wave7 and "Worktrees and branches" in wave7
+    assert "is named `issue-<N>`" in wave7
+
+
 def test_la7_launch_without_a_usable_worktree_record_calls_nothing(
     fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
 ) -> None:
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 0cf0e3923..68ead7db9 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2837,7 +2837,9 @@ STAGE_TEXT_PINS = {
             # with roles; the card-moving text is unchanged. Digests before this merge: 1593 branch
             # 56f49b1f1b009d751b291a936a79f93f26b5de717c0d0efd477ead315bf8262b, integration
             # df335706ca1b67df024ad069b0644bed37a8f1ae2461ac041c43112c28adbd32.
-            "ba3185192ab3aeb288c43269e75c66524f336f9723d5870d4fc610b6fd362705",
+            # Issue 1418 added the Branch name: paragraph to the common block; the card-moving
+            # text (the stage.md clause) is unchanged. The previous digest was ba3185192ab3aeb288c43269e75c66524f336f9723d5870d4fc610b6fd362705.
+            "ead57039e5f8158887149c6d11b4a791fc1758121bd02ea3c1084b4774e91f91",
         ),
     ],
 }
diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index 9d24fcc4e..544f05b70 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -236,6 +236,20 @@ def test_c9_secrets_line_in_every_prompt_equals_the_contract(level, submit, stag
     assert lines[0] == contract[0]
 
 
+@pytest.mark.parametrize("stage", STAGES)
+@pytest.mark.parametrize("submit", [False, True])
+@pytest.mark.parametrize("level", LEVELS)
+def test_1418_branch_name_pointer_is_in_every_prompt_once(level, submit, stage):
+    lines = [
+        line
+        for line in _render(level, submit, stage).splitlines()
+        if "HOW-WE-WORK.md" in line and "Worktrees and branches" in line
+    ]
+    assert len(lines) == 1
+    assert lines[0].startswith("Branch name: ")
+    assert "never a reason to stop" in lines[0]
+
+
 # Issue 980: the marker rule of the `common` block. MARKER_SENTENCE is the one sentence
 # that the worker contract (WC-20) and the launch prompt both carry word for word.
 MARKER_SENTENCE = (

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changed no symbol definition that code outside its own diff depends on (Markdown is not in the index; new test functions have no callers).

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
