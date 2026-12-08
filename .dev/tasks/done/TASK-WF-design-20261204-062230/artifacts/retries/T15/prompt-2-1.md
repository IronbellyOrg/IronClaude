60a9974339ddaf34e9ba247e637cd4eac61970a4
Review one task for spec compliance.

Task brief: ## Task 15: Re-key and extend the write-verb registry in `tests/skills/test_worker_contract.py`

Depends on: Task 9, Task 10, Task 11, Task 12, Task 13

Edit `WRITE_VERB_CLASSIFICATION` in `tests/skills/test_worker_contract.py` (the rows for the skills folder are at `:4008-4179`; the audit is `_check_all_classified` at `:2866` and the two tests at `:4295` and `:4299`). Every registry row whose line Tasks 10 to 13 reword must be replaced by a row keyed on the new exact line text, not only two `SKILL.md` rows. At least: `src/superclaude/skills/sc-issue-protocol/SKILL.md` lines 89 and 90 (the call rule and the allowed-write list, reworded by Task 10); `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 9 (key at `:4151-4158`, reworded by Task 12); and `SKILL.md` line 120 (key at `:4136-4142`) if Task 10 edits that line in place. Each new row has category `never-worker` and a one-line reason in the style of the neighbouring rows ("/sc:issue is on the never-as-worker list; ..."). Add a `never-worker` row for the one `gh api graphql` line of `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` if Task 9 wrote one. Add no row for text that names no `gh api` or `gh pr`.

Acceptance criteria:
T15.AC1: `uv run pytest tests/skills/test_worker_contract.py -k "classified or stale or each_classification or read_only_entries" -v` passes.
T15.AC2: No entry is left whose line no longer exists (`test_classification_table_has_no_stale_entries`) and no `gh api` or `gh pr` line in the skills, commands or agents folders is unclassified (`test_every_write_verb_hit_is_classified`).
T15.AC3: Every row whose key line Tasks 10 to 13 reworded (at least `SKILL.md` lines 89 and 90, `refs/create.md` line 9, and `SKILL.md` line 120 if edited in place) is re-keyed, and no old key is left behind.
T15.AC4: Each new row has a category matching `_CATEGORY_RE` and a one-line reason.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 60a9974339ddaf34e9ba247e637cd4eac61970a4
Diff against the start snapshot: --- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4103,10 +4103,10 @@
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule).",
+        "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule). A second exception is the GraphQL calls of `scripts/issue_prepare.py` (only with `--prepare`): the repository comes only from `<R>`, passed as the `owner` and `name` variables, never as inline names or a brace placeholder.",
     ): (
-        "read-only",
-        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write",
+        "never-worker",
+        "/sc:issue is on the never-as-worker list; this line states the gh call rule and names the GraphQL calls of scripts/issue_prepare.py (--prepare only) as an exception to it, and makes no write itself",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
@@ -4127,10 +4127,10 @@
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.",
+        '- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher\'s trigger label, only with `--prepare`), the GraphQL reads and the one Project-field mutation of `scripts/issue_prepare.py` (only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.',
     ): (
         "never-worker",
-        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
+        "/sc:issue is on the never-as-worker list; its type, field, comment, dependency and --prepare setup writes run only in the coordinator or person session",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
@@ -4151,7 +4151,7 @@
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash). No other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule. Only the orchestrator writes to GitHub: besides `gh issue create --repo <R>` and `gh issue comment <N> --repo <R>`, its only GitHub field write is the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values`). The related comment goes up with `gh issue comment <M> --repo <R> --body-file <file>` on the existing issue, or is edited with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, and the dependency writes are the POSTs of Wave 5 step 6a (`gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`). Create mode makes no ClickUp call and no self-assignment (B6).",
+        "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash). No other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule. Only the orchestrator writes to GitHub: besides `gh issue create --repo <R>` and `gh issue comment <N> --repo <R>`, its only GitHub field write is the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values`). The related comment goes up with `gh issue comment <M> --repo <R> --body-file <file>` on the existing issue, or is edited with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, and the dependency writes are the POSTs of Wave 5 step 6a (`gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`). Create mode makes no ClickUp call and no self-assignment (B6), except with `--prepare`.",
     ): (
         "never-worker",
         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",

Delta diff from the previous reviewed tree (empty on the first review): --- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4105,8 +4105,8 @@
         "gh api",
         "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule). A second exception is the GraphQL calls of `scripts/issue_prepare.py` (only with `--prepare`): the repository comes only from `<R>`, passed as the `owner` and `name` variables, never as inline names or a brace placeholder.",
     ): (
-        "read-only",
-        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; the GraphQL calls of scripts/issue_prepare.py are named only as an exception to the path rule, and this line makes no write",
+        "never-worker",
+        "/sc:issue is on the never-as-worker list; this line states the gh call rule and names the GraphQL calls of scripts/issue_prepare.py (--prepare only) as an exception to it, and makes no write itself",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_worker_contract.py:4108 anchor="Each new row has category `never-worker`" chk=n,n,n,y family=category-literal fix=change the category of the re-keyed SKILL.md call-rule row to never-worker with a reason in the style of the neighbouring rows covers="Each new row has category `never-worker`" first=A1 origin=new: the re-keyed row for the SKILL.md call rule keeps the category read-only while the task body says the re-keyed rows get never-worker.
Saved-probe re-check hit locations (may be empty): 4008:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
4104:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
4128:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
4136:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",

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
