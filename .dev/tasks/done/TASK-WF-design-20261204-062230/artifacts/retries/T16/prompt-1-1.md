2ed0850807409937c78058db2d1f7edc5edc2e25
Review one task for spec compliance.

Task brief: ## Task 16: Add the `--prepare` section and the trial procedure to `docs/designs/sc-issue-command.md`

Depends on: Task 9, Task 3

Edit `docs/designs/sc-issue-command.md` (28 mentions of the issue command; its sections run from `## 1. Purpose and scope` to `## 20. Acceptance criteria for the implementation`). Add a new final section `## 21. --prepare (issue 773)` that summarises, in plain words: the three flags and the five STOP codes, the helper `scripts/issue_prepare.py` and where it runs (claim Wave 3b, create step 6b), the closed Status and level words and the guards (empty or Backlog Status only, no Status or Pipeline write on an approved issue, a missing Project item is reported and never added), what is never written (`Approved`, grant rows, labels, Project items), and the one live trial of source section 9.1 as a procedure that needs the owner's separate go (the five steps and the unverified facts table of source section 9.2). Then read each statement at lines 18, 20, 34, 201, 211, 232, 287 and 295 that says create or claim writes only the Complexity field or no other field, and add "except with `--prepare` (section 21)" where it says nothing else is written. The file must not contain the text "watcher always passes `--pipeline none`".

Acceptance criteria:
T16.AC1: Section 21 exists and names the three flags, the helper path, Wave 3b, step 6b, the four writes, the never list and the trial procedure with its "needs the owner's separate go" sentence.
T16.AC2: Every statement named above that says no other field is written now carries the `--prepare` exception.
T16.AC3: `uv run pytest tests/docs/test_watcher_docs_wording.py -v` passes.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 2ed0850807409937c78058db2d1f7edc5edc2e25
Diff against the start snapshot: --- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -231,7 +231,7 @@
 4. Rename `<D>` to `.dev/issues/<N>/`, then read the type back (`gh issue view <N> --repo <R> --json issueType`) and list it as not set when it is empty or different.
 5. Complexity field: when `scout.md` lists the field and the option, write `.dev/issues/<N>/complexity-field.json` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`; read the values back and list the field as not set when the POST fails or the value is absent.
 6. Standard or deep with all flags given and a disagreement in Wave 2: post `.dev/issues/<N>/create-review.md` (from `templates/create-review-comment.md`, marker `<!-- sc:issue:create-review -->`) with `gh issue comment <N> --repo <R> --body-file ...`.
-7. Print the issue URL, the directory, every `not applied` line and every `not set` line. A failed type or field never stops the run once the issue exists. No ClickUp call (B6). No self-assignment.
+7. Print the issue URL, the directory, every `not applied` line and every `not set` line. A failed type or field never stops the run once the issue exists. No ClickUp call (B6). No self-assignment, except with `--prepare` (section 21).
 
 ## 9. Next-step chains (what `next-steps.md` may contain)
 
@@ -292,7 +292,7 @@
 
 ## 11. Labels, issue type and fields
 
-The only classifications `/sc:issue` ever sets (B7). It never creates a label, an issue type or an issue field. `--claim` changes none of them.
+The only classifications `/sc:issue` ever sets (B7). It never creates a label, an issue type or an issue field. `--claim` changes none of them, except with `--prepare` (section 21), whose trigger label, Status and Pipeline are setup, not classification.
 
 | Classification | Values | Set by |
 |---|---|---|
@@ -515,3 +515,34 @@
 9. `make verify-sync` passes; the tests of section 16 pass; `uv run pytest tests/core tests/commands` passes; the `src/superclaude` path grep shows no new hit in the new primitives.
 
 > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
+
+## 21. `--prepare` (issue 773)
+
+> **Added 2026-12-04 (issue 773).** Where sections 8 and 11 say that create or claim writes no other field, sets no assignee on create, or changes no label, type or field, read "except with `--prepare`".
+
+`--prepare` is the person's yes, typed on the command, to four setup writes for one issue: assign it to the running login, apply the watcher's trigger label, set the Project Status and set the Project Pipeline. It works in both modes and never sets `Approved`.
+
+**Flags and STOP rules.** `--prepare` (a switch), `--prepare-status <backlog|research|spec|plan|debug|ready>` and `--prepare-level <none|worktree|full|full-submit>`; `--prepare-level` is the value of the Project's `Pipeline` field, not `--pipeline`. Five STOP rules run before Activation: `E-PREPARE-NEEDS-FLAG`, a usage rule for a value outside its list, `E-PREPARE-STATUS-NOT-SETTABLE` (implement, in-progress, in-review and done belong to the watcher and the coordinator), `E-PREPARE-READY-NEEDS-LEVEL` (a Ready issue with no Pipeline never starts) and `E-PREPARE-PIPELINE-CLASH` (`--claim --prepare` with an explicit `--pipeline worktree` or `full`). With `--prepare` and no `--pipeline`, a claim runs at level `none`: a manual launch would write a handoff the coordinator never adopts, and that open handoff would block the watcher's later claim (`handoff-open`).
+
+**Where it runs.** The helper is `scripts/issue_prepare.py` of the skill (standard library only). Claim runs it in Wave 3b, right after the assignment, with `--membership-reads 1`; create runs it in step 6b, after the dependency writes, with `--membership-reads 3`. The rules are written once in `refs/prepare.md`. It reads first, writes only the difference, reads each value back and prints one `prepared:`, `already:` or `not set:` line per item, so a repeat makes no write.
+
+**Guards.** The Status words are Backlog, Research, Spec, Plan, Debug and Ready; the Pipeline words are None, Worktree, Full and Full Submit. Pipeline is written first and Status last. Status is written only when it is empty or Backlog. Neither is written when the issue is already approved or the approval cannot be read. An issue that is not on the Project is reported and never added. The Project is the one the watcher uses (the repository's only Project, or the defaults file entry), checked against a generated watcher config.
+
+**Never written.** The `Approved` field, a grant row or any approval, a label, a Project item, a Project field or option. Status or Pipeline on an approved issue. A Status that is neither empty nor Backlog.
+
+**The one live trial (needs the owner's separate go; this section is not that go).** It answers whether a login with less than admin rights can make the four writes.
+
+1. Run `/sc:issue --create "<test description>" --mode feature --type other --depth quick --prepare --prepare-status research --prepare-level worktree` under the login the owner names.
+2. Read back from GitHub, not from the command's output: the assignee, the trigger label, the Project Status and Pipeline, and that `Approved` is unset.
+3. Run the claim form on the same issue (`/sc:issue --claim <N> --prepare ...`); expect no write and four `already:` lines.
+4. Record on the issue the trial belongs to: which login ran it and its repository and Project roles, whether the issue reached the Project by itself within 9 seconds, and the exact `not set` lines of any denied write.
+5. Close the test issue (the owner's choice whether to keep it).
+
+| Unverified fact | Handled until the trial |
+|---|---|
+| A login with less than admin rights can assign, label and write Project fields | A denied write is reported per item and never stops the run |
+| The `gh` token has the `project` scope | A scope error prints `fix: gh auth refresh -s project` |
+| A new issue reaches the Project by itself | Create reads up to 3 times, then reports `issue is not in the Project` |
+| The issue read exposes `Approved` as an issue field value | The watcher reads it that way; an unparseable read blocks the Status and Pipeline writes |
+| The trigger label exists in the repository | Never created here; reported as missing |
+| The Project has the Status and Pipeline options | A missing option is reported, never created |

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
