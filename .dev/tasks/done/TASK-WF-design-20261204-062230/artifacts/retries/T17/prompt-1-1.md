c2af3f543fd557b1c817650b1b662f21d8310915
Review one task for spec compliance.

Task brief: ## Task 17: Add the new flags to the `/sc:issue` section of `docs/user-guide/commands.md`

Depends on: Task 7

Edit `docs/user-guide/commands.md`, section `### /sc:issue - GitHub Issue Claim and Create` (`:307-357`). Add `[--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]` to both lines of the syntax block (`:313-316`), three rows to the options table (`:320-328`) in the same wording as `commands/issue.md`, two examples to the examples block (`:347-355`: a create with `--prepare --prepare-status research --prepare-level worktree`, and `/sc:issue --claim 302 --prepare`), and one paragraph after the paragraph at `:330` that says what `--prepare` sets, that `Approved` stays the owner's, that a claim with `--prepare` runs at level `none` unless `--pipeline` says otherwise (and `--pipeline worktree` or `full` with `--prepare` stops with `E-PREPARE-PIPELINE-CLASH`), and that an issue not yet on the Project is reported, not added. Keep every other sentence; do not add the text "watcher always passes `--pipeline none`".

Acceptance criteria:
T17.AC1: The syntax block, options table, examples and the explanatory paragraph all name the new flags.
T17.AC2: `uv run pytest tests/docs/test_watcher_docs_wording.py tests/commands/test_worktrees_command.py -v` passes.
T17.AC3: The existing `--pipeline` rows and examples are unchanged.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: c2af3f543fd557b1c817650b1b662f21d8310915
Diff against the start snapshot: --- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -311,8 +311,8 @@
 **Syntax:**
 
 ```
-/sc:issue --claim <number|url> [--pipeline worktree|full|none] [--submit]
-/sc:issue --create "<description>" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>]
+/sc:issue --claim <number|url> [--pipeline worktree|full|none] [--submit] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
+/sc:issue --create "<description>" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
 ```
 
 **Options:**
@@ -326,9 +326,14 @@
 | `--type <type>` | create | chosen by a worker | Area of the change: `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install` or `other`; a feature in `tests` gets the issue type Test, otherwise the area is recorded in `flags.md` and no label is applied for it |
 | `--pipeline worktree\|full\|none` | claim | `full` or `worktree`, picked from the issue | How far the coordinator-started agent goes (see the levels below); omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`, a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; `worktree` and `full` create the worktree and write a handoff, and the coordinator starts the agent in it; `none` creates no worktree and launches no agent |
 | `--submit` | claim | off | Only with `--pipeline full`: the agent also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. Takes no value |
+| `--prepare` | both | off | Your yes to four setup writes for this issue: assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline. It never sets `Approved` and records no grant row or approval. Takes no value |
+| `--prepare-status <word>` | both | not requested | The Project Status to set, only with `--prepare`: `backlog`, `research`, `spec`, `plan`, `debug` or `ready`. It is set only when the current Status is empty or Backlog; `implement`, `in-progress`, `in-review` and `done` are not settable |
+| `--prepare-level <word>` | both | not requested | The value of the Project's `Pipeline` field that the watcher reads later, only with `--prepare`: `none`, `worktree`, `full` or `full-submit` (the option Full Submit). It is not `--pipeline` |
 
 `--depth`, `--mode` and `--type` work with `--create` only; `--pipeline` and `--submit` work with `--claim` only (`E-CLAIM-ONLY-FLAG`), and `--submit` with `--pipeline worktree`, with `--pipeline none` or with no `--pipeline` stops with `E-SUBMIT-NEEDS-FULL` (write `--pipeline full --submit`). An explicit `--pipeline` always wins over the picked level. The issue watcher never relies on the default: it passes the Pipeline value of the issue as `--pipeline <level>`, with a `--stage` unless the issue is in Ready (`none` is one level among them). There is no repository option: the repository is always `origin`.
 
+`--prepare` sets an issue up for the watcher in one command: it assigns the issue to you, applies the watcher's trigger label when the repository already has it, and sets the Project Status and Pipeline you name, reading each value back and listing anything it could not set. `Approved` stays the owner's: `--prepare` never sets it, records no grant row, and writes no Status or Pipeline on an issue that is already approved. A claim with `--prepare` and no `--pipeline` runs at level `none` (no worktree, no agent), because a manual start would block the watcher's later claim; `--pipeline worktree` or `--pipeline full` together with `--prepare` stops with `E-PREPARE-PIPELINE-CLASH`. An issue that is not on the Project yet is reported (`issue is not in the Project`), never added.
+
 **Claim levels (`--pipeline`):**
 
 With no `--pipeline` the claim picks `full` or `worktree` from the issue (see the options table above); an explicit `--pipeline` always wins.
@@ -352,6 +357,8 @@
 /sc:issue --claim 302 --pipeline full --submit
 /sc:issue --create "The sync check misses deleted skill files" --mode bug --type cli --depth standard
 /sc:issue --create @notes/new-command.md --depth deep
+/sc:issue --create "The sync check misses deleted skill files" --mode bug --type cli --prepare --prepare-status research --prepare-level worktree
+/sc:issue --claim 302 --prepare
 ```
 
 It posts directly to GitHub, without showing the comment or the issue body for approval first. The one exception is `--create`: it first checks the repository's existing issues (a script runs several searches and fetches the candidates' bodies, and a judging agent that has no shell tool reads them, because other people wrote that text), and it asks one question only when the drafted issue contradicts what you said (your description, an instruction or a flag you passed), when an existing issue already asks for the same outcome (a Duplicate: nothing is posted, and you can have your details added as a comment on that issue instead) or when one already covers part of the work (an Overlap: it recommends posting with the overlap stated or commenting instead, and you can overrule it). It keeps and lists everything else it added, links related issues, and records Blocked by and Blocks relationships through GitHub's issue dependencies. It never creates labels, issue types or issue fields: a mode label that the repository does not have, and an issue type or Complexity field it cannot set, are skipped and listed in the final output. On claim it also assigns the matching ClickUp task, only when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set; `--create` never touches ClickUp. The claim itself never runs a step of `.dev/issues/<N>/next-steps.md`: the coordinator-started agent does, at the level you chose (with `--pipeline none` there is no worktree and you run them yourself from this checkout). A re-claim reuses the existing worktree and starts no second agent, also when you re-claim from inside the worktree: an earlier handoff of the issue that is not yet settled makes the new one `blocked`, and only the coordinator starts an agent. Worktree or handoff problems are warnings: the issue stays assigned and the comments stay posted.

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
