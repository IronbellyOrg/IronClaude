07f9b2b4d4916c12e23f69da5ef3919d75af4863
Review one task for spec compliance.

Task brief: ## Task 16: Hand the design-side patches and the owner steps to the people who own them

Depends on: Task 15

Covers review findings CR-01 (design copy), CR-10 (design half), CR-02 (the reversal note) and the open item OI-1 (see ./source.md section 7 rows CR-01, CR-02, CR-10, OI-1; section 8 items 1, 7, 10, 11).

Write `./artifacts/owner-handoff.md` with these parts, each quoting the exact old text and the exact new text:
- Identity design, the proof line near its line 337 and the sentence near its line 352 (`if it would push one`): the new proof command with `--frozen-head --timeout 1800` and the restored clause. Also the proof command in the body of issue 1268, item 9.
- Release-testing design (`git show origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md`), decision D19.2 near its line 540: the sentence that says level 1 `waits for CI` gains the arming condition (the wait is armed only after a clean review, report-only, max rounds or no response, and a conflicting pull request skips it with `pr_conflicting`).
- Issue 1276: the line `No new state or rebase guard is needed` is reversed for the freeze by the choice to record it through `run_started` (CR-02); say what flipping that choice back to the documented limit would change (the text in six files and the tests of Tasks 11 to 13).
- OI-1, in plain English, one line each: the hook install on the agents' machines, creating the staging branch (a person in their own shell), applying its ruleset (admin), the parity run to `PARITY_OK items=21` (admin), the proof pull request and the vendor settings (app owner); who does each and why code cannot.

Acceptance criteria (ids in source order):
T16.AC1: The file has all four parts, each patch part quotes real old text (checked against the output of the `git show` commands above) and the new text, and no absolute path appears in it.
T16.AC2: Nothing is created on GitHub or in a design branch by this task.
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: 07f9b2b4d4916c12e23f69da5ef3919d75af4863
Diff against the start snapshot: 
--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/owner-handoff.md
# Owner handoff for issue 1388 (frozen head and branch names)

Written 2026-12-15. Nothing in this file was created on GitHub or in a design branch. Each patch quotes the old text exactly (checked against the live source on the date above) and gives the new text. The runbook in `docs/developer-guide/branch-protection.md` already carries the new proof command; these patches make the design copies and the issue text agree with it.

## 1. Identity design (branch `clayphi/release-identity-file`, file `.dev/designs/20261210-identity-file/design.md`)

Finding CR-01: the proof command lets the agent push a fix to the proof pull request's own head at the default level, and the closing sentence of section 13.3 is not a guard.

Patch 1a, line 337 (start of section 13.3's first paragraph). Old text:

> Opened and watched with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`

New text:

> Opened and watched with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`

Patch 1b, line 352 (last sentence of the paragraph that starts "When P1 to P8 hold"). Old text:

> Fixes that `--monitor 3` proposes for a comment line are not wanted: if it would push one, stop the run and record why.

New text:

> The proof run is frozen (`--frozen-head`), so it pushes nothing to the proof head. If a vendor fix is needed, open a new proof pull request from a fresh head (runbook step R3) instead of repeating the run on the old one.

Why: at level 3 the skill applies, commits and pushes a fix with no operator step, so "stop the run" cannot be followed. `--frozen-head` caps the run at level 1, which never pushes. `--timeout 1800` matches the frozen command of the release script; it does not change the 300 second silence window.

## 2. Issue 1268 (open): the proof line in the acceptance list and the commands paragraph

Patch 2a, acceptance item 9 (the ninth checkbox). Old text:

> A proof pull request into `staging`, opened with `/sc:pr-submit --monitor 3` and closed without merging,

New text:

> A proof pull request into `staging`, opened with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800` and closed without merging,

Patch 2b, the "Commands, in order" paragraph. Old text:

> R6 proof pull request through `/sc:pr-submit --monitor 3`

New text:

> R6 proof pull request through `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800`

The issue stays open. Nothing here says staging is ready.

## 3. Release-testing design, decision D19.2 (branch `clayphi/release-testing-skill`, file `.dev/designs/20261210-release-testing/design.md`, line 540)

Finding CR-10 (design half). The skill now waits for CI at the frozen level only when the review ends clean, report-only, at the maximum rounds or with no Augment response, and a pull request that still conflicts skips the wait with `pr_conflicting`. Old text (inside D19.2):

> it arms, polls Augment and Codex, classifies, verifies each finding, diagnoses with `/sc:troubleshoot`, waits for CI and reports;

New text:

> it arms, polls Augment and Codex, classifies, verifies each finding, diagnoses with `/sc:troubleshoot`, waits for CI only when the review ended clean, report-only, at the maximum rounds or with no Augment response (a pull request that still conflicts skips the wait with `pr_conflicting`), and reports;

The same line 540 also exists in this repository as `docs/designs/sc-release-testing.md:540` (a tracked copy with the same D19.2 text). It was left unchanged by this work: patching one copy would make the two differ, and the design branch belongs to its owner. If the owner patches the design branch, the same new text applies to the tracked copy in one step.

## 4. Issue 1276 (pull request 1311 merged): the sentence that is no longer true

Finding CR-02. Old text in the issue body:

> No new state or rebase guard is needed.

What changed: a frozen run now records the freeze in the run log (the `run_started` event field `frozen_head`), so `--resume` keeps the freeze instead of needing the flag typed again. That is new recorded state, so the sentence is reversed for the freeze. New text:

> The freeze is recorded in the run log by the `run_started` event, so `--resume` keeps it. No rebase guard is added: the skill and the command now say it never merges the base into the pull request head.

If the owner flips this choice back to the documented limit (type `--frozen-head` again with `--resume`), these change: the retype sentence returns in six texts (`SKILL.md`, `pr-submit.md`, `refs/state-machine.md`, `refs/loop-guard.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`), the `frozen_head` key leaves `rebuild_state` in `run_log.py`, the `recorded_frozen_head` field leaves `RunConfig` in `fsm.py`, and the tests added by Tasks 11 to 13 are removed. A resumed run that is not typed again would then run at level 3 and could push to the pull request head, which is the risk the record removes.

## 5. Open item OI-1: what only a person can do (issue 1268 stays open)

Code cannot do these, because each one needs an account or a machine the agents do not have. Do not mark staging ready until the parity run below prints `PARITY_OK items=21`.

The step names (R0 to R8) are those of the runbook table in `docs/developer-guide/branch-protection.md`, section "Set up the staging branch".

1. Install the hooks on the machines that run agents (issue 1268's fifth checkbox; R0 checks the versions): the person who owns each machine runs `superclaude install`, because the installed hook files sit in that person's own Claude config folder and the parity script only reads them.
2. Create the staging branch from the development tip (R1): a person in their own shell, any account with push access, because a launched agent session cannot do it.
3. Apply the staging ruleset and read it back (R2): the owner, because creating a ruleset needs an admin login.
4. Sign the GitHub CLI in as the owner's admin account and add the read scopes (R4), then run `scripts/staging_parity.py --cut-from <sha>` on the machine that runs the agents (R5): the owner, because the script reads bypass actors, Actions settings, hooks, keys, apps and organization settings, and those reads answer NEEDS-ADMIN without an admin login.
5. Run the proof pull request (R6, next section of the runbook) with the new command `--monitor 3 --frozen-head --timeout 1800`: the agent, after the head branch is pushed. Then the owner runs the parity script again with `--pr <N>`, which must print `PARITY_OK items=21` (the parity run needs the admin login).
6. If the proof shows a review bot silent (R3): the owner of the app account fixes the vendor setting, then a new proof pull request is opened from a fresh head. Only the app owner can change those settings.
7. Close the proof pull request, delete its branch and paste the final parity output into issue 1268 (R7), then take the added scopes off the CLI (R8): the agent for R7 (the owner if the guard refuses), the owner for R8.

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: none (a handoff artifact; no source or test file changed, test extras skipped). Sources for checking the quoted old text, copied read-only: identity design (branch clayphi/release-identity-file) at /tmp/impl-1388/identity-design.md; release-testing design (branch clayphi/release-testing-skill) at /tmp/impl-1388/rt-design.md and the tracked copy docs/designs/sc-release-testing.md in this checkout; issue 1268 body at /tmp/impl-1388/chk.rGciQh/1268.md; issue 1276 body at /tmp/impl-1388/chk.rGciQh/1276.md. The parent checked every quoted old text with grep -F (all found) and found no absolute path, no dash character in the handoff. The OI-1 steps follow the runbook table (docs/developer-guide/branch-protection.md rows R0 to R8). The new proof command in the patches is the one in the runbook proof section. The tracked design copy docs/designs/sc-release-testing.md was deliberately left unchanged and the handoff says why.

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
