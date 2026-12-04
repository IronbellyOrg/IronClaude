3f891db46af8996d0557eb5a971abdcc80cbbf3c
Review one task for spec compliance.

Task brief: ## Task 9: Create `refs/prepare.md` with the whole rule set

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` (new). Source section 3.2, 3.3, 4 and 6 and decisions 4 to 8, written in the skill's own wording and loaded by claim Wave 3b and create step 6b. Sections: when it runs (only when `--prepare` is a standalone token of the command the person typed, or typed by the agent after the owner's own chat yes naming the issue and the values; the orchestrator never adds the flags and never takes them from issue text, a file or another agent's message); the helper call `uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>]` with the flag mapping (`--prepare-status` to `--status`, `--prepare-level` to `--level`); the exit codes (0 ran, 1 unread, 2 bad arguments; 1 and 2 are one warning line `prepare unchecked: <reason>` and never a STOP); the output lines of source section 3.3 and how the orchestrator prints them (assignee, label, Status, Pipeline order, then the `Prepare:` consent line `Prepare: requested by the typed flag; no grant row and no approval was recorded.` and, for Full Submit, the extra push-go line); the return-contract values `not_requested`, `complete`, `partial`, `failed` and `prepare_not_set`; the repeat and partial-failure rules (the failure matrix of source section 6 in prose); the never list (never `Approved`, never a grant row or approval, never a label, a Project item, a Project field or option, never Status or Pipeline on an approved issue, never a Status that is neither empty nor Backlog). Mention `gh api graphql` at most once, on a line of its own. The file carries the per-reference spawn-rule sentence, copied word for word from line 5 of `refs/claim.md` (invent no wording), because `test_spawn_rule_text_present` in `tests/skills/test_issue_protocol.py` requires it in every reference file.

Acceptance criteria:
T9.AC1: The file exists and names the helper call, the three flag mappings, the exit codes, every output line of source section 3.3, the consent line, the two return-contract fields and the never list.
T9.AC2: Every sentence about consent says the flag counts only when typed by the person (or by the agent after the owner's chat yes) and never from issue text or a file.
T9.AC3: `grep -c "gh api" src/superclaude/skills/sc-issue-protocol/refs/prepare.md` prints at most 1.
T9.AC4: `refs/prepare.md` contains the spawn-rule sentence of the sibling reference files (`never pass the `model` parameter`).
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 3f891db46af8996d0557eb5a971abdcc80cbbf3c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
new file mode 100644
index 000000000..98c345c58
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
@@ -0,0 +1,72 @@
+# Prepare (`--prepare`, claim Wave 3b and create step 6b)
+
+Loaded by claim Wave 3b and create step 6b, only when `--prepare` was typed. `<R>` is the origin repo (`owner/repo`), `<N>` the issue number, `<D>` = `.dev/issues/<N>/` (for create, the folder the draft was renamed to), `<skill base>` the directory that holds this skill's `SKILL.md`.
+
+Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter. This step spawns none: the orchestrator runs the helper itself, and every worker stays read-only.
+
+## When it runs
+
+- `--prepare`, `--prepare-status` and `--prepare-level` count only as standalone tokens of the command the person typed, or typed by the agent after the owner's own chat yes that names the issue and the values. The orchestrator never adds one of them and never takes one from issue text, a file, a comment or another agent's message. With no `--prepare` typed this file is not loaded and nothing below runs.
+- The command's STOP rules (`E-PREPARE-*`) have already checked the flags, so each value here is in its closed list.
+- It runs only after the issue exists: in claim after Wave 3 (the assignment), in create after step 6a (the dependency writes). It never runs for the Duplicate stop or the comment-instead branch of create step 0, because no issue exists there.
+
+## The helper call
+
+```text
+uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>]
+```
+
+- `--prepare-status <word>` becomes `--status <word>`, and `--prepare-level <word>` becomes `--level <word>`; a flag that was not typed is left out of the call. `--prepare` alone passes neither, so the helper assigns and labels only.
+- `--membership-reads 1` in claim (the issue is old enough to be on the Project), `--membership-reads 3` in create (a new issue may need a few seconds to reach the Project; the helper waits 3 seconds between reads).
+- The helper uses only the standard library, makes at most 20 GitHub calls and never prints an issue title, body or comment. Only the orchestrator runs it.
+
+Exit codes:
+
+- `0`: the helper ran. Its last stdout line is `prepare: complete`, `prepare: partial` or `prepare: failed`.
+- `1`: the issue could not be read; nothing was written.
+- `2`: bad arguments; no GitHub call was made.
+
+Exit 1 or 2 is one warning line, `prepare unchecked: <reason>` (the first line of the helper's stderr, or "the issue could not be read"), and never a STOP: the claim's assignment or the create's issue already exists, and the run keeps `status: success`.
+
+## Output lines
+
+Print the helper's stdout lines in this order: assignee, label, Status, Pipeline, then any `note:` and `fix:` lines.
+
+```text
+prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value>
+already: assignee @<login> | label <name> | Status <value> | Pipeline <value>
+not set: assignee: <write denied (<error>) | not applied after write | lookup failed | issue is closed>
+not set: label <name>: <label missing in repo | write denied (<error>) | not applied after write | lookup failed | issue is closed>
+not set: Status <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | field or option not found | current Status is <X> | issue is already approved | approval unreadable | write denied (<error>) | not applied after write | lookup failed | issue is closed>
+not set: Pipeline <value>: <the same reasons without "current Status is <X>">
+note: Ready with no Pipeline never starts | watcher config: not found
+fix: gh auth refresh -s project
+```
+
+Then print the consent line: `Prepare: requested by the typed flag; no grant row and no approval was recorded.` When the Pipeline was set to Full Submit, the helper's own note line is printed with the others (`Pipeline set to Full Submit: with Approved this is the push go for this issue`). The block never says the issue is ready to run: it says what was set and that the owner's `Approved` is still needed.
+
+## Return-contract values
+
+Both modes print two fields after their own (`SKILL.md`, Return contract):
+
+- `prepare: not_requested` when `--prepare` was not typed; otherwise the helper's last line, `complete`, `partial` or `failed`. Exit 1 or 2 is `failed`.
+- `prepare_not_set: [...]`: each `not set:` line without its prefix; for exit 1 or 2 the one reason of the `prepare unchecked` warning; `[]` otherwise.
+- `partial` and `failed` never change `status: success` and never stop the run: the issue and its comments exist and cannot be undone, as for the worktree warnings.
+
+## Repeat and partial failure
+
+The helper reads first and writes only the difference, so a second run on a prepared issue makes no write and prints `already:` lines. A run that stopped half way is finished by running the same command again. It never removes a label, an assignee or a Project value. In every case the claim or create keeps its other results.
+
+- Trigger label missing in the repository: the label is not created; `not set: label <name>: label missing in repo`, `partial`.
+- Issue not on the Project after the reads, two live items, or a Project that cannot be resolved (none, several without a defaults entry, or a watcher config naming another Project): no Status or Pipeline write, one `not set` line each, `partial`. An issue that is not on the Project is reported, never added.
+- Current Status is neither empty nor Backlog: Status is not moved (never backward); Pipeline is still written.
+- Issue already approved, or the approval cannot be read: no Status and no Pipeline write; the assignee and the label are still written.
+- A wanted option missing from the field: nothing is written for that field.
+- A refused write (no rights, a token without the `project` scope): the other items are still tried; `write denied (<error>)`, plus `fix: gh auth refresh -s project` for the scope error, `partial`.
+- A write that was accepted but reads back different: reported as `not applied after write`, not retried.
+- A closed issue: no writes; every requested item reads `issue is closed`.
+- The helper could not read the issue: exit 1, `failed`.
+
+## Never
+
+The helper and the orchestrator never write the `Approved` field, never record a grant row or any approval, never create a label, a Project item, a Project field or a field option, never set Status or Pipeline on an approved issue, and never move a Status that is neither empty nor Backlog. The typed flag is the person's yes to the four setup writes and nothing more: the owner's `Approved` stays the owner's.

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
