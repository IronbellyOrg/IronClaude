---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-020517
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# One naming rule for work branches (issue 1418)

Source: ./source.md
Goal: The guide section "Worktrees and branches" in `src/superclaude/core/HOW-WE-WORK.md` is the only place that states how a work branch is named, with every other allowed name; every other instruction file points to it and no longer prescribes the `feature/`, `fix/` or `docs/` prefixes; the branch-creating skill and the pull request skill print a warning (never a refusal) for a name that breaks the rule; one agreement test fails when a pointer is removed or a repeated rule drifts.

## Constraints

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

## Phase 1: Agreement check first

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

## Phase 2: The rule and the documents that repeat it

## Task 2: Put the other allowed names into the guide section and refresh its plugin copy

Depends on: Task 1

Covers: REQ-1418001, REQ-1418008

Edit `src/superclaude/core/HOW-WE-WORK.md`, section "Worktrees and branches" (lines 410-418) only, then copy the whole file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Make exactly these six edits. The resulting section, measured at 498 words with the test's own count and with every old and new key phrase exactly once, is in `.dev/tasks/archive/TASK-WF-issueSummary-20261226-012023/artifacts/guide-section-draft.md` (review finding N1); use it as the text to reach.

- Line 412: remove the sentence "A worktree is a second checkout on its own branch." (a definition, not a rule).
- Line 415: remove the last sentence "A removed worktree means a new one." ("while it still exists" and the first bullet already say it). The sentence before it stays whole, with all five named states: "Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask."
- Line 416: end the last sentence at "it must still match on repository, issue and branch." (remove ", because that match proves it is the same work", a reason, not a rule).
- Line 417: remove " (cleanup reads it as an issue)" after "no run of 2 to 4 digits" (a reason, not a rule).
- Line 417: change "A login that has a run of" to "A login with a run of".
- Line 417: after "keeps the launcher's `issue-<N>` name." and before "After creation", add: "Work with no issue: `<login>/<words>`, same limits. Also allowed as named: `release-prep-<date>-<time>`, `post-release-vX.Y.Z`, `promote-<sha7>`, `auto/upstream/...`, a child worktree's generated name. Another project's own rule comes first. A mismatch is warned, never refused."

If the count is over 500 after these edits, stop and report; do not drop a rule, a named state or a pinned phrase, and do not raise the cap.

Acceptance criteria:
- The section states the form for work with no issue, the five other allowed names, the host-project precedence and the warning-only rule, and still states every rule it stated before, including "several worktrees" and "a worktree missing from `orca worktree list`" as reasons to stop and ask; `len(section.split())` is at most 500; the section is pure ASCII and does not hold the word "exception".
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py tests/core/test_claude_md_worktree_rule.py tests/commands/test_routing_plugin_parity.py -q` passes except for `agreement_errors` findings about files that Tasks 3 to 9 change; every `_KEY_PHRASES` case, the word cap, the backticked example check and `test_mirror_is_byte_identical` pass.
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports no difference, and no line of the guide outside the section changed.
- Start state: none, reads no runtime id at start: src/superclaude/core/HOW-WE-WORK.md:417

## Task 3: Replace the old prefixes in the root instructions, the contributing guide, the shared rules and the documentation index

Depends on: Task 2

Covers: REQ-1418002

Edit these files:

- `CLAUDE.md`, two lines only, both above the pinned worktree section. Line 128 becomes: ``**Branch structure** (roles in `.github/branch-roles.conf`): release `master` ← development `integration` ← work branches (`<login>/issue-<N>[-<words>]`)`` (15 bytes more than today). Line 132 becomes the first workflow step with the text `Work on the branch that came with your Orca worktree (see **Names** below)` after its number (4 bytes more than today). The file then has 18804 bytes, under the cap of 18846. The pointer to the guide section that the agreement test needs is already in the file at line 155, which is not edited.
- `docs/developer-guide/contributing-code.md` lines 182, 188, 208 and 214: replace `feature/<your-change>` and `feature/your-feature-name` by a name of the rule's form (for example `<login>/issue-<N>-<words>`), and add one sentence with a link to `../../src/superclaude/core/HOW-WE-WORK.md`, section "Worktrees and branches".
- `docs/developer-guide/documentation-index.md` line 55: replace "Work lands on `feature/*`, `fix/*` and `docs/*` branches cut from the development branch (... which still describes the two-branch flow `master` <- `integration` <- `feature/*`)" by a statement that work lands on branches named as the guide section "Worktrees and branches" of `HOW-WE-WORK.md` says, cut from the development branch; leave the rest of the paragraph as it is.
- `src/superclaude/core/RULES.md` line 184 and the same line of `plugins/superclaude/core/RULES.md`: the Right example no longer uses `feature/auth`; it shows a work branch named by the project's rule and names `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", as the rule where the project states none. Both files get the identical new line.

Acceptance criteria:
- None of the four files prescribes `feature/`, `fix/` or `docs/` as a branch prefix; each contains `HOW-WE-WORK.md` and `Worktrees and branches`.
- `git diff -- CLAUDE.md` shows lines 128 and 132 only, and `wc -c CLAUDE.md` prints at most 18846.
- `uv run pytest tests/core/test_claude_md_worktree_rule.py tests/core/test_project_claude_md_absolute_rules.py -q` passes with no test changed.
- Line 184 of `src/superclaude/core/RULES.md` and of `plugins/superclaude/core/RULES.md` are identical, and no other line of either file changed.
- `RULES.md` names the guide by `~/.claude/HOW-WE-WORK.md` and holds no `src/superclaude` path.
- Start state: none, reads no runtime id at start: CLAUDE.md:128

## Task 4: Mark the Git standards guide as not used in this repository

Depends on: Task 2

Covers: REQ-1418002

Edit only `docs/developer-guide/git-standards-protocols.md`. The document describes another project's scheme (frontmatter id `GFXAI-GIT-STANDARDS-PROTOCOLS`; release-prefixed `feature/`, `bugfix/`, `docs/` and `hotfix/` names at lines 96, 229-256 and 272). Do not rewrite it. Add a clearly visible note directly under the first heading (line 50) and the same short note directly under the heading "### Branch Types and Naming" (line 229): the branch naming scheme on this page is not used in IronClaude; work branches here are named as `HOW-WE-WORK.md`, section "Worktrees and branches" says (link `../../src/superclaude/core/HOW-WE-WORK.md`).

Acceptance criteria:
- A reader who opens the page, or jumps straight to the naming table, sees before any naming example that the scheme is not used here and where the rule in force is.
- The file contains `HOW-WE-WORK.md` and `Worktrees and branches`; the only changed lines are the two added notes (frontmatter, tables and examples are untouched).

## Phase 3: The skills that create or publish a branch

## Task 5: Add the naming warning to branch creation in the git skill and update the git command examples

Depends on: Task 2

Covers: REQ-1418002, REQ-1418003, REQ-1418008

Edit `src/superclaude/skills/sc-git-protocol/refs/branch.md`, `src/superclaude/commands/git.md` and `tests/skills/test_git_protocol.py`, then copy the two source files byte for byte to `plugins/superclaude/skills/sc-git-protocol/refs/branch.md` and `plugins/superclaude/commands/git.md`.

- `refs/branch.md`, section "## create": add one step after the existing-name refusal and before `git switch -c` (renumber the later steps): a naming note that is a warning and never a refusal. When the host project states its own branch naming rule (its `CLAUDE.md` or contributing guide), compare the name with that rule; when it states none, compare it with `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches" (plugin installs: `refs/HOW-WE-WORK.md` of the sc-recommend skill). On a mismatch print one line that says which rule the name breaks, then continue with the create: do not refuse, rename or ask because of the name. A branch that the host project's `.github/branch-roles.conf` names for a role (development, staging, release) gets no note; with no roles file, no name is skipped (review finding F2). The three shared checks (lines 7-9) and the two refusals of the create section (protected name, existing name) keep their wording.
- `commands/git.md` lines 83-84: the two examples use a name of the rule's full form, `clayphi/issue-289-wtrule` (the guide's own example, which the checker accepts), in place of `feature/login`.
- `tests/skills/test_git_protocol.py`: add one test that reads `refs/branch.md` and asserts that the create section holds the warning step with the words `never a refusal` and the pointer, that the step comes after the existing-name refusal and before the `git switch -c` step, and that the sentences of the protected-name refusal, the existing-name refusal and the `git check-ref-format` name check are still present.

Acceptance criteria:
- `/sc:git branch create <name>` instructions warn on a naming mismatch and state in words that the create still runs; no new refusal, rename or question was added, and the existing refusals are unchanged.
- `uv run pytest tests/skills/test_git_protocol.py tests/commands/test_routing_plugin_parity.py tests/commands/test_git_command.py -q` passes, including the new warning test and the existing plugin copy checks.
- Each plugin copy is byte-identical to its source, and neither `git.md` holds `feature/login`.
- `refs/branch.md` holds no `src/superclaude` path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/refs/branch.md:7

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

## Phase 4: Release, worker and coordinator instructions

## Task 8: Name the release exceptions in the release guide and the three release skills

Depends on: Task 2

Covers: REQ-1418005

Edit these five files and two test files; change no command line, branch name or step order in any of them.

- `docs/developer-guide/release-procedure.md`, at the `post-release-vX.Y.Z` step (line 255): one sentence saying that `post-release-vX.Y.Z` is an exception to the work-branch form, listed under "Also allowed as named" in `HOW-WE-WORK.md`, section "Worktrees and branches" (link `../../src/superclaude/core/HOW-WE-WORK.md`). The pinned line `git switch -c post-release-vX.Y.Z origin/<development>` stays as it is.
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, at the Wave 3 line that reads the current branch (line 67) or in its "Will not" list near line 114: one sentence saying that the prep branch it finds (for example `release-prep-<date>-<time>`, made by the release pipeline) is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", and that this skill takes the branch as it is and never renames or creates one.
- `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, the "Branch discipline" guardrail (line 454): one sentence saying that the feature branch is named by the host project's own rule first and, where it states none, by `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", where `post-release-vX.Y.Z` is listed under "Also allowed as named" as an exception to the work-branch form.
- `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`, near the bookmark deletion step (line 58) but outside the numbered command list: one sentence saying that the bookmark `promote-<sha7>` is a temporary name and an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches".
- `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md`, after the fix agent bullet (line 7): one sentence saying that the fix worktree name `issue-<n>-<words>` is the ordinary form of `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", not an exception.
- `tests/skills/test_release_prep_protocol.py`: one assertion that the prep skill holds the pointer and still says it makes no worktree or checkout.
- `tests/skills/test_release_testing_protocol.py`: one assertion that `refs/promote.md` and `refs/fix.md` each hold the pointer, that `promote.md` still holds `git push origin --delete promote-<sha7>` and that `fix.md` still holds `--name issue-<n>-<words>`.

Acceptance criteria:
- Each of the five files names its own case (exception or ordinary form) and holds `HOW-WE-WORK.md` and `Worktrees and branches`; the three skill files use the installed path and hold no new `src/superclaude` path.
- The promotion bookmark name, the post-release branch name, the release-prep steps and the issue-based fix worktree form are unchanged: `git diff` of the five files shows added sentences only.
- `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_testing_protocol.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py -q` passes, including the new assertions.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-prep-protocol/SKILL.md:67

## Task 9: Point the worker contract and the coordinator's worker-start reference to the rule, then refresh the development copies

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

Covers: REQ-1418006, REQ-1418007, REQ-1418008

Edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`, `tests/skills/test_worker_contract.py` and `tests/skills/test_coordinator_protocol.py`.

- `WORKER-CONTRACT.md`, section "### Feature worktree and child worktrees" (lines 311-316): add one bullet. A child worktree keeps the name Orca generates for it; that generated name is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", so it is never warned about and never renamed. The coordinator creates the child; a worker still creates no worktree and no branch (WC-13). The pinned placement sentence at line 129 stays word for word.
- `refs/start-worker.md`: add one line, keeping the file a placeholder ("Scaffolding" line unchanged), within the 25-line cap and free of the forbidden words and write verbs that `tests/skills/test_coordinator_protocol.py` checks: `Names: the issue worktree is named as ~/.claude/HOW-WE-WORK.md, section "Worktrees and branches", says; a child worktree keeps its generated name, an exception that section lists under "Also allowed as named".`
- `tests/skills/test_worker_contract.py`: one assertion that the child worktree section holds the pointer and the words `Also allowed as named`, and that the file still says a worker never creates a worktree.
- `tests/skills/test_coordinator_protocol.py`: one assertion that `refs/start-worker.md` holds the pointer and still starts its body with the scaffolding line.

Then run `make sync-dev` followed by `make verify-sync`, and run the agreement test file once more, saving the output to `./artifacts/t9-postchange.log`.

Acceptance criteria:
- The two files point to the rule and state how a child name is handled (kept as generated, an exception the guide section lists as allowed); no sentence grants a worker the right to create a worktree or a branch, and `refs/start-worker.md` still says it is a placeholder owned by a later child of issue 716.
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_worker_contract.py -q` passes, including the two new assertions.
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py tests/core/test_claude_md_worktree_rule.py tests/core/test_project_claude_md_absolute_rules.py tests/commands/test_routing_plugin_parity.py -q` passes completely; `./artifacts/t9-postchange.log` holds the run of the agreement test file, and together with `./artifacts/t1-prechange.log` it shows the agreement test failing before the change and passing after it.
- `make verify-sync` exits 0 after `make sync-dev`; nothing under `.claude/` is staged.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:311
