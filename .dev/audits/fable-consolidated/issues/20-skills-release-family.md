**Priority:** Medium

## In plain words

Background: The skills cleanup-audit, release, release-testing, release-split, post-release, git and closeout have four medium and 20 low defects. Three of the medium ones are in one script, `repo-inventory.sh`, and the three-pass audit hit one of them while it ran. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: the inventory script of `/sc:cleanup-audit` numbers its batches wrongly (seen live on 2026-12-25) and every release-testing command refuses once the repository has 500 open issues; there are workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The skills cleanup-audit, release, release-testing, release-split, post-release, git and closeout have four medium and 20 low defects. Three of the medium ones are in one script, `repo-inventory.sh`, and the three-pass audit hit one of them while it ran. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: the inventory script of `/sc:cleanup-audit` numbers its batches wrongly (seen live on 2026-12-25) and every release-testing command refuses once the repository has 500 open issues; there are workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `repo-inventory.sh` produces batches of the requested size, numbered once across domains.
- G2: Each medium finding is fixed with a test.
- N1: Do not change the release procedure.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The audit of 2026-12-25 got 36 uneven batches of 47 to 270 files instead of batches of 50 from `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh` and re-split them by hand. | VERIFIED | `grep -n 'defect in the audit tool' .dev/audits/fable-cleanup-audit/AUDIT-ALL.md` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: 24 code review findings (4 medium, 4 low ones about input checks) and 4 cleanup items; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `repo-inventory.sh:63, 130, 188` (git checked in the wrong folder, test files classed as backend, batch counters lost in a subshell); add a test that runs it on a small temporary repository.
  - Step 2: Fix `sc-release-testing-protocol/scripts/common.sh:288` (the 500-issue limit).
  - Step 3: Decide `sc-cleanup-audit-protocol/templates/finding-profile.md`, which only the install file list names.
  - Step 4: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/skills tests/release_prep -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-cleanup-audit-protocol/**`, `sc-release-protocol/**`, `sc-release-testing-protocol/**`, `sc-release-split-protocol/**`, `sc-post-release-protocol/**`, `sc-git-protocol/**`, `sc-closeout-protocol/**`, `sc-release-prep-protocol/**` (all under `src/superclaude/skills/`), the tests that load these scripts; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/20-skills-release-family.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/20-skills-release-family.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1468 and #1476 open (release pipeline); #429 open (post-release suite).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills tests/release_prep -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test runs `repo-inventory.sh` on a temporary repository of 120 files with batch size 50 and asserts 3 batches numbered 1 to 3.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills tests/release_prep -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `grep -n 'defect in the audit tool' .dev/audits/fable-cleanup-audit/AUDIT-ALL.md`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the release procedure.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All code review findings here except the batch numbering, which the three-pass audit saw happen.

## Findings

33 statements about 18 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 29; audit 3, the three-pass cleanup audit of 2026-12-25: 4). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/20-skills-release-family.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/20-skills-release-family.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1225 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh` (strongest grade: medium; same fault from two sides: the code review found it by reading, and audit 3 hit it while it ran)
  - C-0712 · audit 2 · medium · `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:63` · The inventory checks git in the working directory, not in the target, and applies target-relative exclusion rules to paths that are not target-relative Evidence: `if FILE_LIST=$(git ls-files -- "$TARGET" 2>/dev/null | apply_scope); then` [NOT RE-READ]
  - C-0713 · audit 2 · medium · `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:130` · Test files in common languages are classified as backend, so the tests domain is nearly empty Evidence: `*.py|*.go|*.rs|*.java|*.rb|*.php|*/api/*|*/services/*|*/models/*|*/controllers/*)` [NOT RE-READ]
  - C-0714 · audit 2 · medium · `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:188` · Batch numbers restart at 1 for every domain because the counters change inside a pipeline subshell Evidence: `echo "$domain_files" | while IFS= read -r file; do` [NOT RE-READ]
  - C-0786 · audit 2 · low · `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:5` · The header says the scope file holds one regex per line with # comments, but only lines starting with EXCLUDE: are read Evidence: `# SCOPE_FILE=path: per-project file; one extra regex per line, '#' for comments` [NOT RE-READ]
  - C-0787 · audit 2 · low · `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:148` · A loop that counts into a variable nobody reads, forking once per file per domain Evidence: `echo "$FILE_LIST" | while IFS= read -r file; do` [NOT RE-READ]
- `src/superclaude/skills/sc-release-split-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1228 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (strongest grade: medium; only audit 2 names this file)
  - C-0733 · audit 2 · medium · `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:288` · Every release-testing command refuses once the repository has 500 open issues Evidence: `list=$(gh issue list --repo "$R" --state open --limit 500 --json ...` [NOT RE-READ]
- `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0939 · audit 2 · low · `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:47` · Scope count uses a shell default that never applies, so it counts the wrong path Evidence: `- Files in scope: !'find ${0:-.} -type f -not -path '*/.git/*' -not -path' ...` [NOT RE-READ]
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md` (strongest grade: low; only audit 2 names this file)
  - C-0940 · audit 2 · low · `src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md:14` · Pass summary template has no row for REVIEW, the main Pass 1 category Evidence: `| DELETE | N | % |` [NOT RE-READ]
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` (strongest grade: low; only audit 2 names this file)
  - C-0854 · audit 2 · low · The same origin-remote parse is written twice and accepts only three plain URL forms [NOT RE-READ]
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (strongest grade: low; only audit 2 names this file)
  - C-0788 · audit 2 · low · `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:236` · A short pull request title makes every verdict and summary sentence be refused Evidence: `if [ -n "$title" ] && grep -qiF -- "$title" "$file"; then` [NOT RE-READ]
  - C-0789 · audit 2 · low · `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:799` · The merger's profile name goes into the posted note without the text checks every other free text gets Evidence: `name=$(merger_name)` [NOT RE-READ]
  - C-0850 · audit 2 · nit · `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1790` · The usage line leaves out the precedent step, and the evidence step computes a value it never uses Evidence: `[ $# -ge 1 ] || setfail usage "usage: settle.sh ...` [NOT RE-READ]
- `src/superclaude/skills/sc-git-protocol/scripts/vcs.py` (strongest grade: low; only audit 2 names this file)
  - C-0853 · audit 2 · low · Several helpers leave their documented exit codes when an unexpected exception type is raised [NOT RE-READ]
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` (strongest grade: low; only audit 2 names this file)
  - C-0791 · audit 2 · low · `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:908` · Every git call has a fixed 10 second limit, including the full work tree snapshot Evidence: `timeout: float = 10,` [NOT RE-READ]
  - C-0792 · audit 2 · low · `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:926` · The private index is made in the temporary folder without the 'not inside the work tree' check that the plan path applies Evidence: `folder = tempfile.mkdtemp(prefix="vcs-index-")` [NOT RE-READ]
  - C-0793 · audit 2 · low · `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:2661` · The q0-head file is used as a git revision without checking that it is a 40-character commit id Evidence: `q0 = text.strip() if text else None` [NOT RE-READ]
  - C-0855 · audit 2 · low · The ledger line patterns exist in two files and are kept equal by a test, not by one definition [NOT RE-READ]
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py` (strongest grade: low; only audit 2 names this file)
  - C-0794 · audit 2 · low · `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py:185` · A moved submodule is reported as clean because its status record is skipped Evidence: `if kind == "2": # a rename or copy: the next record is the original path` [NOT RE-READ]
- `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` (strongest grade: low; only audit 2 names this file)
  - C-0830 · audit 2 · low · `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:832` · finish rewrites a manifest that is already complete, against the 'never overwritten' statement Evidence: `data.update(status="complete", lineage=lineage)` [NOT RE-READ]
- `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (strongest grade: low; only audit 2 names this file)
  - C-0835 · audit 2 · low · `src/superclaude/skills/sc-release-protocol/scripts/release.sh:679` · release.sh wait has no upper time bound and loops silently on an empty answer Evidence: `while :; do` [NOT RE-READ]
  - C-0836 · audit 2 · low · `src/superclaude/skills/sc-release-protocol/scripts/release.sh:943` · The merge-back step does not check that the pull request comes from this repository Evidence: `list=$(gh pr list --repo "$REPO" --state open --base "$DEV" --head "$REL" --limit 20 \` [NOT RE-READ]
  - C-0864 · audit 2 · low · Installed skill scripts depend on files and names that exist only in this repository or on this site [NOT RE-READ]
  - C-0865 · audit 2 · low · The same helper logic is written out in several scripts and can drift apart [NOT RE-READ]
- `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0957 · audit 2 · low · `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:168` · The release-testing skill states two different lists of scripts that take no role values Evidence: `- Resolve '<R>' from 'origin' only, and pass the three role values to every script ...` [NOT RE-READ]
- `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` (strongest grade: low; only audit 2 names this file)
  - C-0837 · audit 2 · low · `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:222` · The list of dispatch runs is up to ten minutes old when it is used to rule out and to identify a build Evidence: `BASELINE_IDS=$(jq -c '[.[].databaseId]' <<<"$LIST_DISPATCH")` [NOT RE-READ]
- `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` (strongest grade: low; only audit 2 names this file)
  - C-0838 · audit 2 · low · `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:77` · file-tests.sh header describes two different row expansions; the code does only one Evidence: `# Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, ...` [NOT RE-READ]
- `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` (strongest grade: low; only audit 2 names this file)
  - C-0839 · audit 2 · low · `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:82` · live-session.sh passes unchecked values that can be read as options by coder and orca Evidence: `} | coder ssh --wait yes "$WS" -- bash -s 2>&1)` [NOT RE-READ]
  - C-0840 · audit 2 · low · `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:87` · live-session.sh holds a site-specific file path and port although its header says it holds none Evidence: `installed() { coder ssh --wait yes "$WS" -- "sed -n 's/^git_sha=//p' ...` [NOT RE-READ]
  - C-0841 · audit 2 · low · `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:126` · setup saves the sourced environment file's variables into a file under /tmp with default permissions Evidence: `__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0; : >"$__rt_env.tmp" || __rt_bad env` [NOT RE-READ]
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md` (strongest grade: note; only audit 3 names this file)
  - C-1327 · audit 3 · note · **FLAG** `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`. Nothing names it, and its content is repeated in the rules file and the comparator agent. New in Pass 3. [NOT RE-READ]
  - C-1341 · audit 3 · note · **FLAG** `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`: named only by the install file list in `tests/unit/test_cli_install.py:201`. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
