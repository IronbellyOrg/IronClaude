cfb6621d3deb3b5f7fe5944fb8f38942153d5272
Review one task for spec compliance.

Task brief: ## Task 6: Write the one-file skill src/superclaude/skills/sc-release-prep-protocol/SKILL.md

Depends on: Task 3

Create `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` (new; the only file of the new folder; at most 80 lines; follow the shape of `src/superclaude/skills/sc-closeout-protocol/SKILL.md` and its fixed-result handling, not its size). Frontmatter: `name: sc:release-prep-protocol` (the folder name ends in `-protocol`, which `make lint-architecture` checks), `description`, `allowed-tools: Read, Write, Edit, Bash, Skill`. Sections: an intro (the command has validated the arguments; what the skill does and where it stops); `## Repository and GitHub call rules`; `## Waves`; `## Return contract`; `## Error handling`; `## Will Do`; `## Will Not Do`.

Waves (design section 3):
- Wave 0 Intake: `scripts/release_prep.py` exists at the top of the checkout (else STOP `E-NO-SCRIPT`: "`/sc:release-prep` runs only inside an IronClaude checkout that has `scripts/release_prep.py`"); `origin` resolves and is GitHub (STOP `E-NO-ORIGIN`); `gh auth status` (STOP `E-GH-AUTH`, before any other call). Nothing is written.
- Wave 1 State: run `uv run --no-project python scripts/release_prep.py propose [X.Y.Z]`, read only its last line and route by its word: `REFUSED` prints the line and stops; `PROPOSED` with no version names one version with its reason and prints `next: /sc:release-prep X.Y.Z`; with a version go to Wave 2; `PREP_IN_PROGRESS` goes to Wave 2; `PREP_PR_OPEN` stops with the line; `PREP_PR_MERGED` goes to Wave 4.
- Wave 2 Edit: run the release page's prep items in the page's order (precondition, version places, changelog cut, release notes from the template, retire data), by title, skipping an item whose result is already on disk (print `already_final`); then run `check X.Y.Z --base origin/<base>` where `<base>` is the `base=` value of the last line; on `CHECK_FAILED leg=<l>` repair that leg and run `check` again, at most 2 repairs, then STOP `E-CHECK` naming the leg; only then run the stage line `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py` and the commit line `git commit -m "chore(release): prepare X.Y.Z"`. The `check` line must come before the line that stages and commits.
- Wave 3 PR: run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool (normal, not frozen), then read `propose X.Y.Z` once more; its `PREP_PR_OPEN pr=<n>` line is the result. The skill says "Prep stops here: merge the PR, then run the next: line" and never runs a later page item.
- Wave 4 After the merge: `check X.Y.Z --pr <n>` (the number `propose` printed, or the `--pr` the owner typed); print the line, which ends `next: /sc:release-testing --commit <sha>` on a pass.

Return contract: one line printed last also after a stop, the script's last line unchanged, or `RELEASE_PREP STOPPED code=<E-...> next: <one sentence>` for a stop of Wave 0 or `E-CHECK`; above it at most three plain sentences. Error handling table: the stop codes `E-NO-SCRIPT`, `E-NO-ORIGIN`, `E-GH-AUTH`, `E-CHECK`; a `REFUSED` line is not a stop of the skill; `PREP_PR_OPEN` result; `CHECK_FAILED` after the merge prints the fix-PR text; pr-submit ending with no PR leaves the next run to Wave 2. Will Do: read state before any write, edit exactly five paths, run `check` before stage and commit, open the PR only through pr-submit, stop at the owner's hand merge, print the last line. Will Not Do (phrased without the `git ` or `gh ` prefix): never pushes, merges, tags, approves or uses `--admin`; never runs a step of the page after the prep stop line or any `/sc:release*` command; never picks the version by a heading rule; never makes a worktree or a checkout; never posts to GitHub except through pr-submit; never asks the owner a question; never edits a file outside the five paths.

Acceptance criteria (ids added by the orchestrator):
T6.AC1: The file is at most 80 lines, is the only file under `src/superclaude/skills/sc-release-prep-protocol/`, has the three frontmatter keys above and the sections `## Error handling`, `## Will Do` and `## Will Not Do`.
T6.AC2: It contains the sentence "Prep stops here", names the five paths exactly, and the line holding `check` comes before the line that holds the staging and commit lines.
T6.AC3: Backticked `/sc:` tokens in the Waves section are only `/sc:pr-submit` and `/sc:release-prep`; it names no real branch name and no `src/superclaude/` path; it has no em dash and no en dash.
T6.AC4: `make lint-architecture` passes with the new folder.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: cfb6621d3deb3b5f7fe5944fb8f38942153d5272
Diff against the start snapshot: === new untracked file: src/superclaude/skills/sc-release-prep-protocol/SKILL.md (full contents) ===
     1	---
     2	name: sc:release-prep-protocol
     3	description: "Behavioral protocol for /sc:release-prep: prepare a release in a fixed order. A read-only script reports where prep stands and checks the result; this skill runs the release page's prep items, runs the check before it commits, opens the prep pull request through /sc:pr-submit and stops at the owner's hand merge."
     4	allowed-tools: Read, Write, Edit, Bash, Skill
     5	---
     6	
     7	# /sc:release-prep protocol
     8	
     9	The command has already validated the arguments: an optional version `X.Y.Z` and an optional `--pr <n>`. This skill runs in a person's own session, in a prep worktree cut from the development tip. It edits five files, commits them, opens one pull request and stops where the owner has to merge it. It keeps no state file: every run starts by reading the tree, the pull request and the tags again.
    10	
    11	## Repository and GitHub call rules
    12	
    13	- `<R>` is the `origin` repo and nothing else is consulted. The script `scripts/release_prep.py` is the only reader of state and the only source of the word that routes the run. Run it as `uv run --no-project python scripts/release_prep.py <propose|check> ...` and read only its last line.
    14	- The release page `docs/developer-guide/release-procedure.md` owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines. This skill owns the gates and the two lines the page lacks: the stage line and the commit line.
    15	- Edit and stage exactly five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`.
    16	- The prep pull request goes through `/sc:pr-submit --monitor 3` only, never with a frozen head, because review fixes are wanted on it.
    17	- Plain English, no em or en dashes.
    18	
    19	## Waves
    20	
    21	1. **Wave 0, intake.** `scripts/release_prep.py` must exist at the top of the checkout, else STOP `E-NO-SCRIPT`. `origin` must resolve and be GitHub, else STOP `E-NO-ORIGIN`. Run `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call). Nothing is written.
    22	2. **Wave 1, state.** Run `propose` (with the version when one was given) and route by the word of its last line. `REFUSED` or `PREP_PR_OPEN`: print the line and stop. `PROPOSED` with no version: name one version with its reason, print the line and stop. `PROPOSED` with a version or `PREP_IN_PROGRESS`: go to Wave 2. `PREP_PR_MERGED`: go to Wave 4.
    23	3. **Wave 2, edit.** Run the page's prep items in order (precondition, version places, changelog cut, release notes from the template, retire data) and skip an item whose result is already on disk, saying `already_final`.
    24	   - Run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base>`, where `<base>` is the `base=` value of the last line. On `CHECK_FAILED` repair that leg and run it again, at most 2 repairs, then STOP `E-CHECK` naming the leg.
    25	   - Only after the check passes, stage with `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
    26	   - and commit with `git commit -m "chore(release): prepare X.Y.Z"`
    27	4. **Wave 3, pull request.** Run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool, then run `propose` once more. Its `PREP_PR_OPEN` line is the result. Prep stops here: the owner merges the pull request in GitHub, then runs the command again. This skill never runs a later step of the page.
    28	5. **Wave 4, after the merge.** Run `check X.Y.Z --pr <n>` with the number `propose` printed or the owner typed. A pass ends with the line that names the next command and the merge commit sha.
    29	
    30	## Return contract
    31	
    32	One line, printed last, also after a stop: the last line of the script unchanged, or for a stop of Wave 0 or `E-CHECK` the line `RELEASE_PREP STOPPED code=<E-...> next: <one sentence>`. Above it at most three plain sentences: what was done, which pull request, what the owner does next. There is no second summary.
    33	
    34	## Error handling
    35	
    36	| Scenario | Behavior |
    37	|---|---|
    38	| Script missing from the top of the checkout | STOP `E-NO-SCRIPT`: runs only in an IronClaude checkout that has `scripts/release_prep.py`; nothing written |
    39	| No `origin`, or not GitHub | STOP `E-NO-ORIGIN` |
    40	| `gh auth status` fails | STOP `E-GH-AUTH`, before any other call |
    41	| `REFUSED token=<t>` | Not a stop of the skill: the line is the result, nothing was written |
    42	| `CHECK_FAILED` after 2 repairs | STOP `E-CHECK` naming the leg; the working tree is left as it is |
    43	| `PREP_PR_OPEN` | The line is the result; the owner merges, then reruns |
    44	| `CHECK_FAILED` on `check --pr` | No repair of a merged pull request: print the line, its next text says how to fix on a fresh branch |
    45	| pr-submit ends with no pull request | The result carries its status; the next run goes to Wave 2, which is idempotent |
    46	
    47	## Will Do
    48	
    49	- Read the state before any write and print the script's last line.
    50	- Edit the five paths and nothing else.
    51	- Run the check before it stages and commits.
    52	- Open the prep pull request only through pr-submit.
    53	- Stop at the owner's hand merge.
    54	
    55	## Will Not Do
    56	
    57	- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
    58	- Run a step of the page after the prep stop, or any release testing, release or post-release command.
    59	- Choose the version by a heading rule, or make a worktree or a checkout.
    60	- Post to GitHub except through pr-submit, or ask the owner a question.
    61	- Edit a file outside the five paths.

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
