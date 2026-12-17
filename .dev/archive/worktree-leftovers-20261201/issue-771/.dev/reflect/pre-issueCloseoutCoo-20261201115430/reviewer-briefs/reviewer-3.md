# Reviewer brief 3 of 3 (persona: refactorer; model class: opus)

## T1 card excerpt

```yaml
# Tier 1 reflection card (UC-1, mode pre). Inline orchestrator card (hypothesis_source: inline).
mode: pre
subject: the tasklist TASK-WF-issueCloseoutCoo-20261201-114645.md audited against its spec source.md (the design of issue 771)
spec: .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md
coverage:
  parsed_requirements: 0          # the spec carries no R-/REQ-/SPEC-/T- labels (ID_REGEX, fenced code skipped)
  inferred_requirements: 30       # INF-001..INF-030, each quote-pinned to a source.md line (artifacts/coverage-matrix.md)
  coverage_pct: null
  coverage_pct_union: 0.9667
  unmapped_requirements_union: [INF-014]
  S_dev_density: 0.0333
  coverage_degraded: parsed-sparse   # inferred_count (30) > parsed_count (0): Step 1B.2b guard fires, T1 stop forbidden
structural_signals:
  S_scope: 9                      # tasklist items
  S_domains: 2                    # docs (markdown contract, command, guides) and tests
  - id: F-2
    label: MEDIUM
    claim: Task 5 edits docs/user-guide/commands.md, which no section of the spec asks for; the spec lists the contract, the Never bullet, the guide and its mirror, the worktrees command and three test files.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:67 and :79 (the files the design names)
      - docs/user-guide/commands.md:674 (the line Task 5 changes)
    recommendation: either record the user-guide line as an explicit, owner-visible addition or remove Task 5 and mention the stale line in the final summary.
  - id: F-4
    label: NOTE
    claim: The header sentence of the planned bullet says the duty "never pushes" while the Cleanup sub-bullet runs archive, which pushes to the evidence repository after the person's yes; the words "on its own" and the clause that every writing step waits for the yes carry the difference, so it reads correctly but is easy to misread.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:34
  - id: F-5
    label: NOTE
    claim: Task 4 leaves the guide section at 499 of 500 allowed words, so any later edit of that section trips the cap test.
    evidence:
      - tests/core/test_how_we_work_worktree_policy.py:211 (the cap) and the plan's Task 4 (adds exactly 7 words to 492)
risk_register:
  - the new bullet sits inside text that 13 existing tests read (the whole duties section); the plan states the pinned constraints (no `terminal send` text, no wake-order step markers, Wake order and Completion bullets unchanged) and an automatic check of the planned text found none of them violated
  - word cap of the guide section, the 110-line cap of the worktrees command and the write-verb audit of the commands folder are stated as constraints of the tasks that touch them
  - the installed copy of the contract that a live coordinator reads is refreshed by the install command, outside this plan
```

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T11:46:45Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:1-26

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueCloseoutCoo-20261201-114645
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Coordinator post-merge finish: closeout, unfinished work and person-confirmed cleanup (issue 771)

Source: ./source.md
Goal: The coordinator rules in the Issue pipeline duties of the worker contract tell the coordinator what to do after a person merges an issue's pull request (ask before closeout, hand a not-done result to the worktree agent, offer archive-and-delete cleanup only after the person's yes), the worktrees command, the guide and the user guide say the same, and rule tests fail when any required rule is removed.

## Constraints

- Source of every rule: sections 3 to 6 of ./source.md (the design, with the owner's answers recorded in its section 8). Do not add a rule the design does not state, and do not edit the design file.
- The implementing agent makes no commit and no push; every change stays in the working tree for the owner to commit.
- Change only the files a task names. No CHANGELOG entry, no change to the closeout command, the closeout skill, the worktree cleanup script or the never-as-worker list (the line that starts `- **Never-as-worker list**` in the contract stays byte for byte; both `/sc:closeout` and `/sc:worktrees` stay on it).
- The contract is read by tests: the Completion bullet and the Wake order bullet of the Issue pipeline duties stay byte for byte (a test pins the Wake order text equal to a design note); the new text contains no em dash or en dash, no `terminal send` text and none of the wake-order step markers such as `(1) read` or `(2) Leftover files`.
- Files under the commands folder are scanned by a write-verb audit: the worktrees command edit must add none of `git add`, `git commit`, `git push`, `git merge`, `git stash`, `git update-ref`, `git worktree add`, `git worktree remove`, `gh pr` or `gh api`.
- Static rule tests do not prove that a live coordinator follows the rule. Issue 716 (coordinator and hand-back findings C16 to C19), 674 and 761 stay out of scope.
- The design's line numbers are for `origin/integration` at 2eba2d81f; the files on this branch differ, so locate every edit point by the quoted text, not by line number.

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:63-77

```markdown
## Task 3: Let the worktrees command name the coordinator route

Edit `src/superclaude/commands/worktrees.md` (source section D4 and the paragraph "This changes F4" of ./source.md). Make these five edits and nothing else; keep every other line.

- In the paragraph that starts `` `list`, `retire` and `prune` are dry runs``, replace the sentence `` `/sc:worktrees` is for a person only. `` with: `` `/sc:worktrees` is for a person, or for the coordinator after the person's yes in chat for that exact worktree (the Issue pipeline duties in `~/.claude/WORKER-CONTRACT.md` give the steps). `` Keep the next sentence unchanged: `` It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it. ``
- In the section Triggers, replace the sentence `` Explicit only: a person types `/sc:worktrees <verb>`. `` with: `` Explicit only: a person types `/sc:worktrees <verb>`, or the coordinator runs it after the person's yes in chat for that exact worktree. `` Keep `Nothing starts it automatically.`
- In the Options table, in the row whose first cell is `` `--apply` ``, replace `` Pass it only when the person typed it. `` with: `` Pass it only when the person typed it, or, when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree. ``
- In Boundaries under `**Will:**`, replace the line `` - Pass `--apply` only when the person typed it `` with: `` - Pass `--apply` only when the person typed it, or, for the coordinator, only after the person's yes in chat for that exact worktree and only with `retire` ``
- In Boundaries under `**Will Not:**`, add this line after the line `` - Remove, move or clear anything without `--apply` ``: `` - Let the coordinator run `archive` or `retire --apply` before the person's yes in chat for that exact worktree, or run `prune` for it ``

Acceptance criteria:
- The file stays at 110 lines or fewer, holds no em dash or en dash, no `src/superclaude/` path, none of the words `--force`, `--yes` or `--unattended`, and none of the audited write-verb words listed in the Constraints.
- These pinned phrases still occur: `` Pass `--apply` only when the person typed it ``, `` `archive` is the one verb that writes without it ``, `` `list`, `retire` and `prune` are dry runs unless you type `--apply` ``, `` Add `--apply`, a force flag or any other flag of its own ``, `Run as a dispatched worker` and `` never-as-worker list in `~/.claude/WORKER-CONTRACT.md` ``; `uv run pytest tests/commands/test_worktrees_command.py -q` passes.
- `make sync-dev` runs and then `make verify-sync` reports that all components are in sync, and `uv run pytest tests/skills/test_worker_contract.py -q` still passes (its write-verb audit scans this command file).

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:80-87

```markdown
## Task 4: Say in the guide that the coordinator may run cleanup after the person's yes

Edit `src/superclaude/core/HOW-WE-WORK.md` and its mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` with the same change (source section 4 of ./source.md). In the section `## Worktrees and branches`, in the bullet that starts `- **Lessons before removal.**`, replace the text `` `--apply`, and checks that comment first `` with `` `--apply` (the coordinator may, after the person's yes), and checks that comment first ``. Make the identical replacement in the mirror so the two files stay byte for byte equal. The section may hold at most 500 words and it holds 492 now, so the change adds exactly 7 words and no other word; do not add a second occurrence of `Lessons comment`, `pins the worktree` or `checks that comment first`.

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py -q` passes (word cap of 500, pure ASCII, each key phrase exactly once, mirror byte for byte equal) and `cmp` of the two files reports no difference.
- The level table in `src/superclaude/core/CLAUDE.md` is not touched, because the edit is outside the level table; `uv run pytest tests/core -q` passes.

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:88-95

```markdown
## Task 5: Update the user guide entry for who may run the worktrees command

Edit `docs/user-guide/commands.md`. In the entry for `/sc:worktrees`, replace the line that starts `**Who may run it:** a person only.` with: `` **Who may run it:** a person, or the coordinator after the person's yes in chat for that exact worktree (`archive` first, then `retire --apply`, never `prune`). It closes terminals and removes work, so a dispatched worker never runs it: it is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`. `` (source section D4 of ./source.md: the coordinator may run the command after the person's yes, a worker still never does).

Acceptance criteria:
- The file holds no sentence that says `a person only` for `/sc:worktrees`, and none of the three banned phrases of `test_no_text_says_every_verb_is_a_dry_run` (`Every verb is a dry run`, `every verb is a dry run`, `Verbs (a dry run unless --apply is given)`).
- `uv run pytest tests/commands/test_worktrees_command.py -q` passes.

```

### src/superclaude/commands/worktrees.md:13-21

```markdown
# /sc:worktrees: Clean Up Finished Git Worktrees

`/sc:worktrees <verb>` runs the cleanup script of this checkout, `scripts/worktree_cleanup.py`, and prints its table. A worktree is removed only when all eight rules hold: it is a linked worktree of one of our repos, its own pull request is merged, nothing was added after that pull request, every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for the idle floor, and it is not pinned. Untracked and ignored `.dev/` files are first saved to the evidence repo and checked against GitHub. If anything cannot be read or finished, the worktree is kept and the reason is shown.

`list`, `retire` and `prune` are dry runs unless you type `--apply`. `archive` is the one verb that writes without it: it saves to the evidence repo and removes nothing. `/sc:worktrees` is for a person only. It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it.

## Triggers

Explicit only: a person types `/sc:worktrees <verb>`. Nothing starts it automatically.
```

### src/superclaude/commands/worktrees.md:36-41

```markdown
| `list` | Print the table of every worktree of every repo of ours with its decision and reason; removes nothing |
| `archive <worktree>` | Run only the save step for one worktree and print `VERIFIED` when the copy matches GitHub; it writes to the evidence repo with or without `--apply` and removes nothing |
| `retire <worktree>` | Remove one worktree whose work is safe; run it from outside that worktree; takes a path or a unique folder name |
| `prune` | Apply the same decision to every worktree; with `--apply` it removes the removable ones, without it it writes the table to `<out>/prune-<UTC stamp>.md` and `.json` |
| `--apply` | Actually remove (`retire` and `prune`). Pass it only when the person typed it. Without it nothing is removed, closed or cleared |
| `--out <dir>` | The folder for the table files and the per-repo lock files; never inside a worktree (default `~/.local/state/worktree-cleanup`) |
```

### src/superclaude/commands/worktrees.md:70-83

```markdown
## Boundaries

**Will:**

- Run the script of this checkout with the arguments the person typed and print its table
- Pass `--apply` only when the person typed it

**Will Not:**

- Add `--apply`, a force flag or any other flag of its own
- Merge anything, push to a source repo or delete a remote branch
- Remove, move or clear anything without `--apply`
- Run as a dispatched worker
- Run outside an IronClaude checkout that has `scripts/worktree_cleanup.py`
```

### src/superclaude/core/HOW-WE-WORK.md:357-366

```markdown
## Worktrees and branches

A worktree is a second checkout on its own branch. Orca creates every worktree, with an agent, at its default location (never raw `git worktree add`). The creator owns the agent; no session creates a worktree for itself.

- **New work gets a new worktree and branch.** One writer per worktree; a second writer gets its own. Supervised workers follow `~/.claude/WORKER-CONTRACT.md`.
- **A fix to delivered work reuses the original worktree while it still exists, after these checks:** same repository, issue and branch; the issue is open (a closed one needs a bug issue `#<M>` named in the fix PR); no other live agent (`orca terminal list`); no uncommitted changes; the PR that counts (`gh pr list --repo <owner>/<repo> --head <branch> --state all`: newest merged, else newest) is merged and none is open. `git fetch origin`, `git merge --ff-only origin/<base>`, check that HEAD moved, and run `orca agent launch`. Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask. A removed worktree means a new one.
- **Check before `/sc:issue --claim` or a Project Status change.** A claim reuses the worktree it finds and starts its agent at once; the watcher claims by itself. Neither refuses an issue that already has a worktree; the iteration start check asks the owner first. A re-run of the claim's own earlier run (no `launch` entry in its `worktree.json`) is exempt. A handoff of unfinished work after the first session has stopped skips only the already-claimed check: it must still match on repository, issue and branch, because that match proves it is the same work.
- **Names:** `<login>/issue-<N>[-<words>]`, at most 24 characters, no spaces; `<login>` is `gh api user --jq .login`. Create with `--name issue-<N>-<words>`; Orca adds the login (use `--branch` if it does not). Words are lowercase letters and digits with no run of 2 to 4 digits (cleanup reads it as an issue). Example: `clayphi/issue-289-wtrule` (24). When the words do not fit, drop them and keep `<login>/issue-<N>`; never stop on it, even when that is over 24. A login that has a run of 2 to 4 digits is left out: use `issue-<N>-<words>`. A worktree made by the claim launcher keeps the launcher's `issue-<N>` name. After creation the agent checks `git branch --show-current` and may run `git branch -m` before any push; never switch branches in a worktree.
- **Lessons before removal.** The owner pins the worktree when the PR opens. After the merge the owner posts a Lessons comment on the issue (what happened, evidence by PR or commit, action) or "no reusable lesson", runs `/sc:closeout`, then unpins. A worktree with no issue keeps its lessons in its own `.dev/` notes; `/sc:worktrees` saves them to the evidence repo before removal (issue 881 covers a worktree with no merged pull request). A person runs `/sc:worktrees archive`, `retire` and `--apply`, and checks that comment first, because cleanup reads none.

```

### docs/user-guide/commands.md:672-675

```markdown
**Stops outside a checkout:** the command runs only inside an IronClaude checkout that has `scripts/worktree_cleanup.py`; anywhere else it prints that and runs nothing.

**Who may run it:** a person only. It closes terminals and removes work, so it is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`.

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:67-69

```markdown
This changes F4. `src/superclaude/commands/worktrees.md` must say the coordinator may run the command and pass `--apply` after the person's yes in chat, and `tests/commands/test_worktrees_command.py` must change from "person only" to "person, or the coordinator after the person's chat yes". The worker boundary does not change: a dispatched worker still never runs it.

## 4. Contract text to add (the rule, for the implementer)
```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:79-79

```markdown
Add the same limits to the **Never** bullet (line 327): start closeout or cleanup without the person's yes; send a not-done instruction with issue text in it. Keep the never-as-worker list (line 23) unchanged: both commands stay on it. Edit `HOW-WE-WORK.md:365` to say the coordinator may ask the person to run or confirm these steps; copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as `CLAUDE.md` requires, and refresh the level-table copy if the edit touches it.
```

## Coverage slice

| Row | Source | Spec line | Best task | Ratio | Match | Verbatim quote |
| INF-014 | inferred | source.md:53 | Task 1 | 0.5 | none | The implementer records this ruling as an owner record in the contract (scope, quoted words, date). |
| INF-021 | inferred | source.md:67 | Task 3 | 0.929 | containment -> Task 3 | `src/superclaude/commands/worktrees.md` must say the coordinator may run the command and pass `--apply` after the person's yes in chat |
| INF-022 | inferred | source.md:71 | Task 1 | 1.0 | containment -> Task 1 | add a bullet **Post-merge finish** that states D1 to D4 |
| INF-023 | inferred | source.md:79 | Task 1 | 0.667 | containment -> Task 1 | Add the same limits to the **Never** bullet (line 327) |
| INF-024 | inferred | source.md:79 | Task 4 | 0.667 | containment -> Task 4 | Edit `HOW-WE-WORK.md:365` to say the coordinator may ask the person to run or confirm these steps |
| INF-025 | inferred | source.md:79 | Task 4 | 0.833 | containment -> Task 4 | copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` |
| INF-026 | inferred | source.md:79 | Task 1 | 0.857 | containment -> Task 1 | Keep the never-as-worker list (line 23) unchanged |
| INF-027 | inferred | source.md:83 | Task 6 | 0.75 | containment -> Task 6 | add tests that pin each required phrase, each with a mutation that removes it and must fail |
| INF-028 | inferred | source.md:94 | Task 8 | 1.0 | containment -> Task 8 | Update `tests/commands/test_worktrees_command.py` for the new rule |
| INF-029 | inferred | source.md:94 | Task 4 | 0.875 | containment -> Task 4 | `tests/core/test_how_we_work_worktree_policy.py` must pass with the mirror equal to its source |
| INF-030 | inferred | source.md:98 | Task 1 | 0.667 | containment -> Task 1 | Check on paper that: a finished, green pull request produces one notice |
