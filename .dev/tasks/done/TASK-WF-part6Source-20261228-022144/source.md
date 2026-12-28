# Issue 1774, part 6 (the last part): branch names in the pr-submit documents

Branch `ironbelly/issue-1774-p6`, from `origin/integration` at 4e8221db74 (part 5 merged).

## Problem

The documents of `sc-pr-submit-protocol` tell the agent to run shell commands with a branch name
pasted in as text. git allows branch names that a shell would treat as more than a name, and a pull
request's author chooses that name. Quotes around pasted text are not enough. This repository is
public: no published text (commit, pull request, comment, test) holds a working attack string.

## Rule

A shell command never holds a branch name as pasted text. The same shell call reads the name into a
variable and uses it only as `"${NAME}"` inside double quotes (braces, because zsh reads `$NAME:x`
as a modifier). An empty or unreadable name stops the command (`${NAME:?}` or a failed read), and
each step keeps its existing failure reason. No guard, check or halt is weakened.

Where each name comes from:

- Pull request base or head: `gh pr view <N> --repo "${REPO:?}" --json baseRefName|headRefName -q ...`,
  with `REPO` read from the origin remote in the same call (the form part 5 introduced).
- Default branch: `gh repo view "${REPO:?}" --json defaultBranchRef -q .defaultBranchRef.name`.
- A value the operator typed (`--base`, `--head`) before a pull request exists: there is nothing to
  read it from, so the agent writes it to a file with the Write tool (no shell reads the text), and
  the command reads it with `NAME="$(cat <file>)"`. The file is new, outside the checkout.
- Protected branch names from `.github/branch-roles.conf` on the base branch: read line by line
  from `git show` output into the variable, never copied by hand.

## Places (found by a scan of every `.md` of the skill and `commands/pr-submit.md`)

`SKILL.md`:

1. Wave 0 all ordinals: the `gh pr create ... --base <base> --head <head>` command (and its
   `--draft` form), and the sentence that names the base for the level 0 rebase.
2. Wave 0 plan gate: `remediate.py gate ... --base origin/<base>`.
3. Wave 0 evidence range check: `--range origin/<base>...HEAD`, `--exclude refs/remotes/origin/<name>`,
   `git show origin/<base>:.github/branch-roles.conf`, `git rev-parse ... refs/remotes/origin/<name>`.
4. Wave 3: `--diff origin/<baseRefName>` passed to the impact skill.
5. Wave 6: `git push origin <target_sha>:<target_branch>`.
6. Wave 6 open check: both `git ls-remote ... "refs/heads/$HEAD_BRANCH"` forms (no braces, and
   nothing assigns the variable in that call).
7. VAL gate VG-1: `--diff origin/<baseRefName>` passed to the impact skill.

`refs/conflict-mechanical.md`:

8. The probe: `probe-merge.sh ... --base <baseRefName>`.
9. Step 10(d): `git ls-remote origin "refs/heads/<HEAD_BRANCH>"`.
10. Step 12: `git push origin <target_sha>:<HEAD_BRANCH>`.

`refs/conflict-intent.md`:

11. Section 10: `git diff --name-only origin/<base>...HEAD`.

Places 4 and 7 are arguments to another skill, not shell text, and that skill later puts the value
into git commands. A variable cannot cross that boundary. They pass the base commit id instead
(`git rev-parse -q --verify "origin/${BASE}^{commit}"`, 40 hex characters), which the impact skill
already accepts (it verifies `<base>^{commit}`). A commit id is safe to paste.

## Not changed, and why

- `commands/pr-submit.md` usage lines and flag table: the operator types a slash command; no shell
  reads that line as written by the agent.
- Messages printed to the operator that mention `origin/<base>` or `<HEAD_BRANCH>` in a sentence
  (the Tier 3 halt template, halt reasons, event field names): they are not commands the agent runs.
  An operator who copies a name from a message into their own shell is not protected by this part.
- `--title` and `--body` text in the create command: not branch names, outside this part.
- Prose that names a branch inside backticks without a program or flag.

## Test (fails first)

In `tests/pr_submit/test_static_grep.py`, one scan over every `.md` of the skill and the command file:

- Command text is each line of a fenced block and each backtick span that holds a program
  (`git`, `gh`, `uv`, `superclaude`, `make`, a `.sh` script) or one of `--base`, `--head`,
  `--diff`, `--range`, `--exclude`.
- It fails on a `<...branch|base|head|ref...>` or `<name>` placeholder in command text (commit id
  placeholders and `/sc:` lines excepted), and on `$BASE`, `$HEAD_BRANCH`, `$NAME` without braces
  or outside double quotes.
- Every command that uses `"${BASE}"`, `"${HEAD_BRANCH}"` or `"${NAME}"` must assign it in the
  same fenced block, or the paragraph must give the reading lines it starts with.
- A self-check feeds the scan a made-up unquoted command and expects a failure, so a new use is
  caught. Limit, to be said in the pull request: a placeholder with none of those words escapes it.

The existing test `test_the_base_name_is_never_pasted_into_a_command` stays. Existing tests that pin
the old command text are updated to the new text, never loosened.

## Acceptance

- The new scan fails on the text at 4e8221db74 and passes after the change.
- `uv run pytest tests/pr_submit tests/skills` passes (this includes the exit code number check that
  part 5 missed), `make lint`, the format check, `make sync-dev` and `make verify-sync` on a clean copy.
- No script, Python code, hook or settings change.

## Constraints

No follow-up issues. No merge. Hosted checks are the full gate (`make test` is not run locally).
`.dev/tasks/` is staged; nothing under `.claude/` or `.dev/issues/` is staged.

## Revision 1

- Replaces package: TASK-WF-part6Source-20261228-014100 (archived under .dev/tasks/archive/TASK-WF-part6Source-20261228-014100/)
- Review report: .dev/reflect/pre-part6Source-20261228-014600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part6Source-20261228-014649 (archived under .dev/tasks/archive/TASK-WF-part6Source-20261228-014649/)
- Review report: .dev/reflect/re-review-20261228-014900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part6Source-20261228-015615 (archived under .dev/tasks/archive/TASK-WF-part6Source-20261228-015615/)
- Review report: .dev/reflect/coordinator-review-part6-20261228-020400/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-part6Source-20261228-020354 (archived under .dev/tasks/archive/TASK-WF-part6Source-20261228-020354/)
- Review report: .dev/reflect/coordinator-review-part6-20261228-021500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-part6Source-20261228-021442 (archived under .dev/tasks/archive/TASK-WF-part6Source-20261228-021442/)
- Review report: .dev/reflect/re-review-20261228-021900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
