89efbc2c9a07ac405edba035bc51baa98477d7f5
Review one task for spec compliance.

Task brief: ## Task 13: Write the command `src/superclaude/commands/skill-creator.md`

Depends on: Task 12

Serves: REQ-01, REQ-04, REQ-08, REQ-41 (design step 8).

Covers: REQ-1572002

Create `src/superclaude/commands/skill-creator.md` per section 2.1 with the exact strings: the frontmatter in the stated key order (`argument-hint: "<what the skill should do> [--capture] [--from <file>]..."`), the title `# /sc:skill-creator: Create a New Skill` and its two sentences, the sections Triggers, Usage, Options, STOP rules, Examples, Outputs, Boundaries, Activation, Related Commands in that order, no `## Unattended mode`, the Boundaries Will and Will Not lines (workers may start the same run; the authorized coordinator continues from the files before a step the worker cannot perform; no permission grant), the exact Activation block (`> Skill sc:skill-creator-protocol`) with the installed path and the project twin, and the four-row Related Commands table. The Will Not line's protected-branch limit uses the phrase "a branch named by a role of the roles file or by the shared protected-branch list" (F1). Only `--capture` and `--from <file>` are flags; any other flag, including `--resume`, `--depth`, `--unattended`, `--name` and `--output`, is an unknown flag in the STOP sentence.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The file exists, begins with `---`, its Options table has exactly the three rows of section 2.1, and `argument-hint` and the Options flags agree (`--capture`, `--from`).
- It holds exactly one `## Activation` heading and one `> Skill` line whose target `sc:skill-creator-protocol` equals the skill `name:`, so the pair is checked by the activation test and by `make lint-architecture` Checks 1 and 2 (the command and skill pair links), which report the pair as linked.
- The STOP sentence matches section 2.1 exactly and the file has no `## Unattended mode` heading, no typed branch name and no `DECISION NEEDED:` text.
- `uv run pytest tests/commands/test_frontmatter_delimiters.py tests/skills/test_worker_contract.py tests/identity/test_no_typed_names.py -q` passes at this point, which shows the command text matches no write-verb pattern and the five classification rows of Task 10 are neither missing nor stale.

AC ids: T13.AC1, T13.AC2, T13.AC3, T13.AC4, T13.AC5
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: 89efbc2c9a07ac405edba035bc51baa98477d7f5
Diff against the start snapshot: diff --git a/src/superclaude/commands/skill-creator.md b/src/superclaude/commands/skill-creator.md
new file mode 100644
index 000000000..ccf0f2982
--- /dev/null
+++ b/src/superclaude/commands/skill-creator.md
@@ -0,0 +1,72 @@
+---
+name: skill-creator
+description: "Create a new IronClaude command and protocol skill pair from an idea or from work done by hand again and again: capture it, rate its complexity, then run brainstorm, design, workflow and implement, commit and push the feature branch and open the pull request with /sc:pr-submit --monitor 3, with no pause after the intake questions"
+category: workflow
+complexity: advanced
+mcp-servers: []
+personas: []
+argument-hint: "<what the skill should do> [--capture] [--from <file>]..."
+---
+
+# /sc:skill-creator: Create a New Skill
+
+`/sc:skill-creator` takes an idea, or work a person did by hand again and again, and creates a new IronClaude command and protocol skill pair: it captures the need, rates its complexity, runs brainstorm, design, workflow and implement, commits and pushes the feature branch, opens the pull request with `/sc:pr-submit --monitor 3` and prints one result block last, with no pause after the intake questions. A new run needs a dedicated, clean IronClaude checkout on a feature branch with no unrelated commits, and nobody else may edit, stage or commit in it until completion, including during an interruption or a transfer.
+
+## Triggers
+
+Explicit only: a person or worker invokes `/sc:skill-creator ...`.
+
+## Usage
+
+```text
+/sc:skill-creator "<what the skill should do>" [--capture] [--from <file>]...
+```
+
+## Options
+
+| Argument | Required | Meaning |
+|---|---|---|
+| `"<what the skill should do>"` | yes | One quoted sentence, not empty. For repeated work it says which job to capture. Flag-like text inside it is data. |
+| `--capture` | no | Start from repeated work visible in this chat. At most once. |
+| `--from <file>` | no | A file that holds evidence of the repeated work (an exported conversation, notes, a runbook, a shell history excerpt, an earlier `.dev/` report). Repeatable, one file per flag. Implies `--capture`. |
+
+## STOP rules (checked before Activation)
+
+Print the usage block and stop, with no write, for: no description; a description that is empty or only spaces; a second description; an unknown flag; `--capture` given twice; `--from` with no value, or with another flag as its value; a standalone `--unattended` token outside the quoted description (this command has no unattended mode). Flag-like text inside the quoted description is data, not a flag. A `--from` file that is missing, unreadable, a folder or too large is checked by the skill in wave 0, because the command reads no file.
+
+## Examples
+
+```text
+/sc:skill-creator "summarize the review threads of a pull request into a checklist"
+/sc:skill-creator "turn the release-notes routine I just did by hand into a skill" --capture
+/sc:skill-creator "turn this runbook into a skill" --from <exported-notes.md>
+```
+
+## Outputs
+
+One result block, printed last and also after a stop of the skill; a usage stop prints only the usage block. A stop prints three lines before the block. The skill writes `.dev/skill-creator/<key>/` (`preflight.md`, `baseline.txt`, `intake.md`, `design-input.md`, the build records, `conflict.md` when an ownership check stops, `stage.txt`, `gate.json`, `commit.md`); its callees write their own folders there and the task package under `.dev/tasks/`; the build changes the repository files the plan names; wave 6 stages all of `.dev/tasks`, commits only the approved plan's files and this run's task package, and pushes the current feature branch; wave 7 opens one pull request on the fork, or attaches to the one that already exists for the branch.
+
+## Boundaries
+
+**Will:** capture the need, rate complexity, run brainstorm, design, workflow and implement without a pause after intake, then commit, push and open the pull request with /sc:pr-submit --monitor 3. Workers may start the same run. The authorized coordinator automatically continues from its files before any step the worker cannot perform.
+
+**Will Not:** grant permissions, proceed without an authorized session, create a worktree, use a shared checkout or a branch named by a role of the roles file or by the shared protected-branch list, publish unrelated work, open a second pull request, merge, force anything, or edit an existing skill.
+
+The full lists are the skill's `## Will Do` and `## Will Not Do`; this section never adds an item they lack.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:skill-creator-protocol
+
+Do NOT proceed with protocol execution using only this command file.
+The full behavioral specification is in `~/.claude/skills/sc-skill-creator-protocol/SKILL.md` (the project `.claude/skills/sc-skill-creator-protocol/SKILL.md` copy in a dev checkout).
+
+## Related Commands
+
+| Command | Difference |
+|---|---|
+| `/sc:workflow` | Plans a change to an existing skill, or a command-only file; the creator prints its planning line when the result is not a new pair |
+| `/sc:brainstorm` | Stops at merged requirements; the creator runs it as one step |
+| `/sc:design` | Writes a spec only; the creator runs it as one step |
+| `/sc:pr-submit` | Opens and watches a pull request for a branch that is already pushed; the creator runs it last |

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
