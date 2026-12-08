Review one task for spec compliance.

Task brief: ## Task 10: Add the documents to the reference index and check the change set

Depends on: Task 7, Task 9

Add one row each for `complexity-framework.md` and `complexity-evaluator-evaluation.md` to the Contracts and design notes table of `docs/reference/README.md`. Run `git add .dev/tasks`, `git add .dev/issues/923` and `git add` of the delivery files, then check the change set. The allowed changed files are the delivery files, the files under `.dev/tasks/` of every package whose id starts with `TASK-WF-planSource` (this plan's own package, its eventual `done/` folder, and each earlier plan of this issue in `archive/`), nothing else under `.dev/tasks/`, and `.dev/issues/923/` (M-01). Write nothing else.

Acceptance criteria:
T10.AC1: `docs/reference/README.md` links both documents and the links resolve.
T10.AC2: `uv run ruff check scripts/complexity_facts.py tests/complexity_facts` and `uv run ruff format --check scripts/complexity_facts.py tests/complexity_facts` pass.
T10.AC3: `git diff --cached --name-only` shows no `.claude/` path and only the allowed changed files named in the step (M-01), and `git status --porcelain` lists no untracked file other than `.dev/reflect/` review folders.
T10.AC4: `git diff --name-only origin/integration...HEAD` plus `git diff --cached --name-only` list only the allowed changed files named in the step: the delivery files, the files under `.dev/tasks/` of packages whose id starts with `TASK-WF-planSource` (this plan's package, its `done/` folder, earlier plans in `archive/`) and `.dev/issues/923/` (M-01); no file of `src/superclaude/skills/sc-issue-protocol/` is changed.
T10.AC5: `uv run pytest tests/complexity_facts tests/docs -q` passes.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: 2e61c861a8e22187e0ff14ce64a430b1e8699323
Diff against the start snapshot: Changed file docs/reference/README.md (diff against the start snapshot):
diff --git a/docs/reference/README.md b/docs/reference/README.md
index c347e2577..7f183be5d 100644
--- a/docs/reference/README.md
+++ b/docs/reference/README.md
@@ -18,3 +18,5 @@ This folder holds reference material: troubleshooting guides, diagnostic procedu
 | [pm-agent-autonomous-reflection.md](./pm-agent-autonomous-reflection.md) | How the PM agent reflects on its own work and saves tokens |
 | [claude-code-history-management.md](./claude-code-history-management.md) | How Claude Code stores conversation history and how to rotate it |
 | [model-aliases.md](./model-aliases.md) | How `opus`, `sonnet` and `haiku` map to ccsession tiers, and the allow-list of the model-alias policy test |
+| [complexity-framework.md](./complexity-framework.md) | How complexity is scored: seven factors from 0 to 3, the area rule, the bands, the labelled examples, the consumers and the tier rule for issue templates (a document only; nothing reads it yet) |
+| [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md) | Where the complexity evaluator should live (Review Panel, skill or script library) and how to compare a script baseline, a small model and Jev |

Staging done by the main agent: git add .dev/tasks .dev/issues/923 and the delivery files. Re-run these read-only checks yourself: 'git diff --cached --name-only' (expect the delivery files, .dev/issues/923/ and .dev/tasks/ packages whose id starts TASK-WF-planSource only; no .claude/ path; none under src/superclaude/skills/sc-issue-protocol/), 'git status --porcelain' (expect no untracked file except .dev/reflect/ folders), 'git diff --name-only origin/integration...HEAD', 'uv run ruff check scripts/complexity_facts.py tests/complexity_facts', 'uv run ruff format --check scripts/complexity_facts.py tests/complexity_facts', 'uv run pytest tests/complexity_facts tests/docs -q', and that the two new README links resolve. Main agent's own results: ruff check and format pass, 108 tests pass, no .claude path, no disallowed path, no untracked file other than .dev/reflect/ folders, both links resolve. Do not change or stage anything.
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
