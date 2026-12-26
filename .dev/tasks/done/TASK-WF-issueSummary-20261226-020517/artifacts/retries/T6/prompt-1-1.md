5500621a504d5e7a2e8e3ac7a1576db778051bc7
Review one task for spec compliance.

Task brief: 
## Task 6: Add the naming warning to the pull request skill at every monitor level and update its command examples

Depends on: Task 2

Covers: REQ-1418003

Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/commands/pr-submit.md` and two test files under `tests/pr_submit/`.

- `SKILL.md`: add one bullet to the Wave 0 list, placed right after the "Wave 0 (all ordinals)" bullet (line 346) and before the plan gate bullet, named "Wave 0 branch-name note (every ordinal, before the PR is opened or attached)". It must not sit in the head binding bullet (line 350), because that bullet is skipped at `--monitor 0`. The name it reads is the `--head` value, or else, also with `--pr <N>`, the branch of the checkout (`$WT` under `--worktree`); the new skill text holds no `gh pr`, `gh api` or git write command text, because `tests/skills/test_worker_contract.py` fails on such a line that has no row in its table (review finding F1). The text of the note is the same as in Task 5: the host project's own rule first, else `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches" (plugin installs: `refs/HOW-WE-WORK.md` of the sc-recommend skill); on a mismatch print one line and continue; never a refusal, never a rename, never a question, and no change to the head binding, the plan gate or any HALT.
- `commands/pr-submit.md` lines 35-38: the four examples use `--head clayphi/issue-289-wtrule` in place of `--head feature/x`, keeping the trailing comments aligned with each other and with line 39.
- Tests: add one test to `tests/pr_submit/test_pre_pr_checks.py` that reads the skill file and asserts that the note exists once, carries `every ordinal`, `never a refusal` and the pointer, and stands before the head binding bullet; and one assertion in `tests/pr_submit/test_worktree_binding.py` that the head binding bullet still holds `pr_head_mismatch` and `pr_head_ok` and does not hold the naming note.

Acceptance criteria:
- `/sc:pr-submit` instructions warn on a naming mismatch at `--monitor 0` as well as at levels 1 to 3, and say in words that the run continues; the head binding bullet, its HALT reason `pr_head_mismatch` and every other STOP or HALT of the skill are unchanged.
- `uv run pytest tests/pr_submit/test_pre_pr_checks.py tests/pr_submit/test_worktree_binding.py tests/pr_submit/test_static_grep.py tests/skills/test_worker_contract.py -q` passes (the last file per review finding F1), including the new checks.
- `src/superclaude/commands/pr-submit.md` holds no `feature/x`; `SKILL.md` holds no `src/superclaude` path that this task added.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:346

AC ids: the bullets under "Acceptance criteria:" are T6.AC1, T6.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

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

Start sha: 5500621a504d5e7a2e8e3ac7a1576db778051bc7
Diff against the start snapshot: 
diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index db28565d0..f542b0acf 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -32,12 +32,12 @@ Explicit only — two activation paths:
 ## Usage
 
 ```text
-/sc:pr-submit --monitor 0 --head feature/x --title "..." --body "..."     # open PR only (zero regression)
-/sc:pr-submit --monitor 1 --head feature/x                                 # arm + poll + propose (no edits)
-/sc:pr-submit --monitor 2 --head feature/x                                 # + fix locally, HALT before push
-/sc:pr-submit --monitor 3 --max-rounds 3 --head feature/x                  # full loop: fix→push→reply→resolve
-/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>    # review only: the PR head never changes
-/sc:pr-submit --monitor 3 --pr <N> --worktree <path>                       # coordinator: the PR branch is checked out in another worktree
+/sc:pr-submit --monitor 0 --head clayphi/issue-289-wtrule --title "..." --body "..."    # open PR only (zero regression)
+/sc:pr-submit --monitor 1 --head clayphi/issue-289-wtrule                               # arm + poll + propose (no edits)
+/sc:pr-submit --monitor 2 --head clayphi/issue-289-wtrule                               # + fix locally, HALT before push
+/sc:pr-submit --monitor 3 --max-rounds 3 --head clayphi/issue-289-wtrule                # full loop: fix→push→reply→resolve
+/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>                 # review only: the PR head never changes
+/sc:pr-submit --monitor 3 --pr <N> --worktree <path>                                    # coordinator: the PR branch is checked out in another worktree
 /sc:pr-submit --resume <repo-root>/.dev/pr-monitor/pr-42-.../monitor-run-42.jsonl
 ```
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index 856deb769..c6889e9e1 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -344,6 +344,7 @@ Wave 8b: (L3, guard on) disposition replies + final release + post-ready window
 ```
 
 - **Wave 0 (all ordinals):** resolve the target repo once from the origin remote (`REPO="$(git remote get-url origin | sed -E 's#^ssh://[^/]+/##; s#^git@[^:]+:##; s#^https?://[^/]+/##; s#\.git$##')"`; only if origin has no URL, fall back to `gh repo view --json nameWithOwner -q .nameWithOwner` — never prefer it, because gh picks an `upstream` remote over `origin`) and the base branch (`gh repo view "$REPO" --json defaultBranchRef -q .defaultBranchRef.name`, overridable via `--base`). BEFORE creating anything: confirm `git remote -v` shows origin = `$REPO` and rebase if behind `origin/<base>` only at L0 (at L1+ the create path does not rebase and does not halt: the branch is already published when `gh pr create` runs, so report how many commits it is behind, a Tier 0 result; with `--pr <N>`, at any level, do not rebase: the PR head is already published, so report how many commits it is behind instead). At L1+, also before creating or attaching, run `scripts/probe-merge.sh --ops-only --repo "$REPO"`: a non-null `foreign_op` (a merge, rebase, cherry-pick, revert or sequencer operation in progress) → HALT before Wave 1 with status `terminal_halted`, reason `foreign_op_in_progress`, nothing created (on `--resume`, `conflict_resume_plan` in `refs/conflict-mechanical.md` decides first). Then open the PR with `gh pr create --repo "$REPO" --base <base> --head <head> --title "..." --body "..."` (at L3 with the guard on the command also carries `--draft`; every other level and the guard-off path keep it as written) and verify the returned URL's `owner/repo` equals `$REPO` (a misroute → HALT). With `--pr <N>`, skip `gh pr create` and attach to that PR instead, checking the URL from `gh pr view <N> --repo "$REPO" --json url`. Pass `--repo "$REPO"` to every poll/reply/retrigger script too. At **L0 (`--monitor 0`)** the FSM never leaves `S0_IDLE` — open the PR and return, byte-for-byte identical to today (AC-1).
+- **Wave 0 branch-name note (every ordinal, before the PR is opened or attached):** a warning, never a refusal. The name it reads is the `--head` value, or else, also with `--pr <N>`, the branch of the checkout (`$WT` under `--worktree`). When the host project states its own branch naming rule (in its `CLAUDE.md` or contributing guide), compare the name with that rule; when it states none, compare it with `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches" (plugin installs: `refs/HOW-WE-WORK.md` of the sc-recommend skill). On a mismatch print one line that says which rule the name breaks, then continue the run: never a rename, never a question, and no change to the head binding, the plan gate or any HALT. A branch that the host project's `.github/branch-roles.conf` names for a role (development, staging, release) gets no note; with no roles file, no name is skipped.
 - **Wave 0 plan gate (every ordinal, before `gh pr create` and before a `--pr <N>` attach):** run `uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root . --base origin/<base>`, adding `--issue <N>` only when the launch prompt names an issue (`<N>` is that number; the owner's publish-ok record for that issue can lift a failed review for the head it names). A direct run, or a `--pr <N>` run, with no issue context omits `--issue`, and the gate then lifts nothing, so a refusal stands. The project copy `.claude/skills/sc-workflow-protocol/scripts/remediate.py` is the second place to look. `<base>` is, for a PR this run creates, the `--base` value or else the repository default branch resolved above; for `--pr <N>`, the PR's own base branch, read first with `gh pr view <N> --repo "$REPO" --json baseRefName -q .baseRefName` (a failed or empty read → HALT, status `terminal_halted`, reason `plan_gate_base_unreadable`, nothing attached), never the repository default. Read the gate's JSON output with `superclaude.pr_submit.fsm.plan_gate_ok(result_json)`. A refusal (exit 1, `status: refused`) → HALT before anything is created, with status `terminal_halted`, reason `plan_gate_refused`, and name each refused package id and key from its `refusals` list. This step is prose that the agent runs: a convergence point, not a deterministic layer. A worker may already have pushed before it reaches this step, so the gate cannot undo a push that has happened. At L3 with the guard on, a `--pr <N>` attach runs the guard's engage before this gate (the Wave 0 engage bullet below), so the PR is a draft before the gate runs; a created PR is opened after the gate, as a draft.
 - **Wave 0 evidence range check (every ordinal, before the PR is opened, before a `--pr <N>` attach and before the first push of the run):** run `superclaude evidence check --range origin/<base>...HEAD --exclude refs/remotes/origin/<name>`, `<base>` as in the plan gate (in a repository that opens its PRs into the development branch, that branch), with one `--exclude` for each protected branch, so that only commits on none of the protected remote branches are checked. The protected names are the `[roles]` values of the base branch's own copy of the roles file, read with `git show origin/<base>:.github/branch-roles.conf` (never the checkout's copy, so a branch cannot add its own name). Name a branch only when `git rev-parse -q --verify refs/remotes/origin/<name>` finds it; when the roles file cannot be read, pass no `--exclude`, so every commit of the range is checked. With `--worktree`, run the check as `(cd "$WT" && superclaude evidence check ...)` with the same arguments. Only exit 0 passes. On any other exit → HALT with nothing pushed and no PR created, status `terminal_halted`, reason `evidence_guard`, and print `E-EVIDENCE-GUARD` followed by the command's output: the refusal lines (exit 1) or why it could not decide (exit 2). A `superclaude` that is not installed (exit 127) or has no `evidence` command also stops with `E-EVIDENCE-GUARD`, never a skip: tell the operator the check did not run and to install a `superclaude` that has `superclaude evidence`. Each of those commits is checked, so a later commit that removes or replaces a refused file does not lift the refusal; this skill never rewrites history, so stop for the repository owner. A repository's CI job `evidence-guard`, where it has one, runs the check on the pull request (it skips one from the repository itself whose head is a protected branch); that job protects a merge only when the repository owner makes it a required check.
 - **Wave 0 create-or-attach engage (L3 with `--merge-guard draft` only):** load `refs/merge-guard.md` (Engage). Right after the PR number is known (the URL the create command returned, or `--pr <N>`), open the run log, mint `run_id` once, take one read, write the ownership request and its settle (cycle `run`), and print the clear command. On `--pr <N>` this runs before the plan gate. The ref holds the create path, the attach path, the crash windows and the halts (`terminal_halted` reason `draft_guard_unavailable` before any edit).
diff --git a/tests/pr_submit/test_pre_pr_checks.py b/tests/pr_submit/test_pre_pr_checks.py
index 4035dd4fb..dced51af8 100644
--- a/tests/pr_submit/test_pre_pr_checks.py
+++ b/tests/pr_submit/test_pre_pr_checks.py
@@ -403,6 +403,29 @@ def test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is():
     assert skill.index(bullet) < skill.index("- **Wave 0 head binding")
 
 
+def test_wave0_branch_name_note_warns_at_every_ordinal_and_never_refuses():
+    """Issue 1418: the naming note is a warning, and L0 gets it too."""
+    from pathlib import Path
+
+    skill = (
+        Path(__file__).resolve().parents[2]
+        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
+    ).read_text(encoding="utf-8")
+    notes = [
+        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 branch-name note")
+    ]
+    assert len(notes) == 1
+    note = notes[0]
+    assert "every ordinal" in note
+    assert "never a refusal" in note
+    assert "~/.claude/HOW-WE-WORK.md" in note and "Worktrees and branches" in note
+    assert "then continue the run" in note
+    assert "src/superclaude" not in note
+    # before the head binding bullet, which L0 skips
+    assert skill.index("- **Wave 0 (all ordinals):**") < skill.index(note)
+    assert skill.index(note) < skill.index("- **Wave 0 head binding")
+
+
 def test_wave0_evidence_range_check_bullet_names_the_command_and_the_stop():
     """Issue 1591: Wave 0 refuses bulky evidence before the PR, and never skips silently."""
     from pathlib import Path
diff --git a/tests/pr_submit/test_worktree_binding.py b/tests/pr_submit/test_worktree_binding.py
index dac7cddaf..e91805240 100644
--- a/tests/pr_submit/test_worktree_binding.py
+++ b/tests/pr_submit/test_worktree_binding.py
@@ -45,6 +45,20 @@ def test_worktree_option_parses():
     assert parse_args(["--worktree", "/x"]).worktree == "/x"
 
 
+def test_head_binding_bullet_keeps_its_halt_and_holds_no_naming_note():
+    """Issue 1418: the naming warning is its own bullet; the binding is unchanged."""
+    skill = (
+        Path(__file__).resolve().parents[2]
+        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
+    ).read_text(encoding="utf-8")
+    bullet = next(
+        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 head binding")
+    )
+    assert "pr_head_mismatch" in bullet and "pr_head_ok" in bullet
+    assert "Worktrees and branches" not in bullet
+    assert "branch-name note" not in bullet
+
+
 def _common_dir(repos: Repos, folder: Path) -> str:
     return repos.git(
         folder, "rev-parse", "--path-format=absolute", "--git-common-dir"

Implementer note (verify it yourself): in `src/superclaude/commands/pr-submit.md` the four example lines 35-38 grew by 15 characters, so line 35 is now longer than the old comment column; to keep the trailing comments aligned "with each other and with line 39" the spaces before the comments of lines 39 and 40 were widened too (whitespace only; all six comments start at column 89). The four named test files printed `1899 passed`.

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
