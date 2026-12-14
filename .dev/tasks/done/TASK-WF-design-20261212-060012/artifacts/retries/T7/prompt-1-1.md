7d3b7ffd304453b5fc9fba824da56ec216d7b25a
Review one task for spec compliance.

Task brief: ## Task 7: Write the thin command src/superclaude/commands/release-prep.md

Depends on: Task 6

Create `src/superclaude/commands/release-prep.md` (new; at most 70 lines), modelled on `src/superclaude/commands/closeout.md` (thin command, usage, STOP rules before activation). Frontmatter: `name: release-prep`, `version: "1.0.0"`, `description`, `category: workflow`, `complexity: standard`, `mcp-servers: []`, `personas: [analyzer]`, `argument-hint: "[X.Y.Z] [--pr <n>]"`, and no `model:` key (`tests/skills/test_model_alias_policy.py` allows aliases only). Sections in closeout's order: a two-paragraph summary (what it does; "for a person, never a worker"); `## Triggers` (explicit only); `## Usage`; `## Options` (two rows: `[X.Y.Z]` optional, no version means a read-only proposal; `--pr <n>` optional, the number of a prep PR whose title is not the fixed one); `## STOP rules` (print the usage block and stop with no write for: a version that is not `N.N.N` (a leading `v` is refused), `--pr` with no version, an unknown flag, a flag with no value, a repeated flag), placed before `## Activation`; `## Examples`; `## Outputs` (the script's last line, printed last also after a stop); `## Boundaries` with `**Will:**` and `**Will Not:**` lists equal in meaning to the skill's Will Do and Will Not Do; a blocking `## Activation` that names `> Skill sc:release-prep-protocol` with the skill's installed copy (`skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder), the way the Activation section of `closeout.md` names its two copies; `## Related Commands` (`/sc:release-testing` starts after the prep merge, `/sc:release` tags, `/sc:post-release` follows the tag, `/sc:release-split` is planning only and is not this one). No `## Unattended mode` section and no `src/superclaude/` path.

Acceptance criteria (ids added by the orchestrator):
T7.AC1: The file is at most 70 lines, has the frontmatter keys above and no `model:` key, and `## STOP rules` appears before `## Activation`.
T7.AC2: It says the command is for a person and is never dispatched as a worker, and has no `## Unattended mode` heading and no `src/superclaude/` text.
T7.AC3: `make lint-architecture` passes with the new command.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 7d3b7ffd304453b5fc9fba824da56ec216d7b25a
Diff against the start snapshot: === untracked file src/superclaude/commands/release-prep.md: diff of the start snapshot (a/) against the file now (b/) ===
diff --git aa/src/superclaude/commands/release-prep.md b/b/src/superclaude/commands/release-prep.md
index f8e4f667d..1f03211fa 100644
--- aa/b/src/superclaude/commands/release-prep.md
+++ b/b/src/superclaude/commands/release-prep.md
@@ -16,40 +16,30 @@ argument-hint: "[X.Y.Z] [--pr <n>]"
 With no version it only proposes one and writes nothing. Run it again after the merge: it checks the merge commit and prints the next command with its commit sha. `/sc:release-prep` is for a person, never a worker.
 
 ## Triggers
-
 Explicit only: the user types `/sc:release-prep`.
 
 ## Usage
-
-```text
-/sc:release-prep [X.Y.Z] [--pr <n>]
-```
+`/sc:release-prep [X.Y.Z] [--pr <n>]`
 
 ## Options
-
 | Argument | Required | Meaning |
 |---|---|---|
 | `[X.Y.Z]` | no | The version to prepare, three numbers and no leading `v`. With no version the run is a read-only proposal |
 | `--pr <n>` | no | The number of the prep pull request, when its title is not the fixed one; needs a version |
 
 ## STOP rules (checked before Activation)
-
 Print the usage block and stop, with no write, for: a version that is not `N.N.N` (a leading `v` is refused); `--pr` with no version; an unknown flag; a flag with no value; a repeated flag.
 
 ## Examples
-
 ```text
 /sc:release-prep
-/sc:release-prep 6.2.0
 /sc:release-prep 6.2.0 --pr 1400
 ```
 
 ## Outputs
-
 One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <text>`. The words are PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK, PREP_MERGED, REFUSED and CHECK_FAILED, or STOPPED when the skill stops itself. Above it, at most three plain sentences say what was done and what you do next.
 
 ## Boundaries
-
 **Will:**
 - Read the state before any write and print the script's last line.
 - Edit the five prep paths and nothing else.
@@ -65,7 +55,6 @@ One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <te
 - Edit a file outside the five paths.
 
 ## Activation
-
 **MANDATORY**: Before executing any protocol steps, invoke:
 > Skill sc:release-prep-protocol
 
@@ -73,10 +62,8 @@ Do NOT proceed with protocol execution using only this command file.
 The full behavioral specification is in `~/.claude/skills/sc-release-prep-protocol/SKILL.md` (the project `.claude/skills/sc-release-prep-protocol/SKILL.md` copy in a dev checkout).
 
 ## Related Commands
-
 | Command | Difference |
 |---|---|
 | `/sc:release-testing` | Starts after the prep merge, with the commit sha this command prints |
-| `/sc:release` | Merges to the release branch and tags |
-| `/sc:post-release` | Follows the tag |
+| `/sc:release`, `/sc:post-release` | Merge to the release branch and tag; follow the tag |
 | `/sc:release-split` | Plans a split of a release; it is not this command |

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
