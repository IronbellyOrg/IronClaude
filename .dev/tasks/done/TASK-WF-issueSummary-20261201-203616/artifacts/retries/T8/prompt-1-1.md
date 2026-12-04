5881ac72e61d6bebc3ede96a40a3e34cb1259a7d
Review one task for spec compliance.

Task brief: ## Task 8: Add ISSUE-TIERS.md with the shipped tier text

Depends on: Task 7

Create `src/superclaude/core/ISSUE-TIERS.md` as one short core file holding the tier rule of section 4 of `./source.md`: the seven factor names (Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options) with the 0 to 3 scale, one line per factor saying what it measures (read the anchors in `docs/reference/complexity-framework.md` lines 27 to 170 and condense them; do not link to that file as the only source because installed copies cannot read `docs/`), the four-row tier table (None, Lite, Standard, Full) read from the top with the first matching row winning, and the rules: score each decision on its own, the issue's tier is the highest tier any one decision reaches, the number of decisions never raises it, the cutoffs are provisional so an agent may go one tier up when unsure, tier None needs no template, and Lite is `ISSUE-BACKLOG.md` for parked work or `ISSUE-HANDOFF.md` for handed-over work, Standard is `ISSUE-STANDARD.md`, Full is `ISSUE-FULL.md`. Add `ISSUE-TIERS.md` to `KNOWN_CORE_FILES`. Write no scoring script. Do not add an issue-template marker to this file: it is guidance, not a body to copy.

Acceptance criteria:
- T8.AC1: `ISSUE-TIERS.md` is in `KNOWN_CORE_FILES`, `uv run pytest tests/cli/test_how_we_work_install.py -q` passes, and it contains no `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework" or "IronbellyOrg".
- T8.AC2: A new test in `tests/cli/test_issue_body_templates.py` asserts the file names all seven factors, all four tier names and the three template file names, and the sentence that the number of decisions never raises the tier.
- T8.AC3: The table rows agree with the tier table of `./source.md` section 4 and with `docs/reference/complexity-framework.md` lines 356 to 369 (a reader comparing the three finds no different cutoff).

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- The "Decided for this work" section of `./source.md` is the agreed spec; nothing in it waits for an owner answer. Where the summary says Recommendation, follow it.
- The final texts of the four `/sc:issue` templates and the base texts of the new family live in comments of GitHub issue 921, not on disk. Read them with `gh issue view 921 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[<n minus 1>].body'` (comment n of the thread is array index n minus 1): comments 1 to 4 are Full part 1, Full part 2, Standard and Lite (each inside a four-backtick markdown fence); comments 6 to 9 are bug simple, bug complex, feature simple and feature complex; comment 10 is the judge review (section 7 lists the changes to apply to the new family); comment 11 is the five bug gaps; comment 12 is the tier rule. This is a read-only GitHub call. Never post, edit or label anything on GitHub.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and `CHANGELOG.md`. Never edit `~/.claude/`, never hand-edit or stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file (`tests/cli/test_issue_body_templates.py` forbids one).
- Leave untouched: the sentence at `src/superclaude/skills/sc-issue-protocol/refs/create.md:82` (pinned byte for byte by `tests/skills/test_issue_worker_agents.py:34-40` and `tests/skills/test_issue_protocol.py:837`), the template table rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, the three `src/superclaude/agents/issue-worker-t{1,2,3}.md` files, the Priority rule set table in `refs/create.md`, and `scripts/estimate_filter.py`.
- Out of scope: any scoring script or code that reads the complexity framework (issue 923 and its consumers), unifying the two unknown-value phrases (`Not known yet` in the `/sc:issue` templates, `N/A: <reason>` in the new family), and editing worker agents.
- No new core file may name the upstream repo, the fork repo, `clickup`, or contain `<!-- sc:issue:` in any form. Repo names in the templates are placeholders such as `<owner/repo>`.
- Find lines by text, not by number: PRs 966, 967, 968 and 1017 moved lines in `SKILL.md`, `commands/issue.md`, `refs/create.md` and `docs/designs/sc-issue-command.md`.
- Run Python through `uv run` only.
Start sha: 5881ac72e61d6bebc3ede96a40a3e34cb1259a7d
Diff against the start snapshot: 
diff --git a/src/superclaude/core/ISSUE-TIERS.md b/src/superclaude/core/ISSUE-TIERS.md
new file mode 100644
index 000000000..5a161940d
--- /dev/null
+++ b/src/superclaude/core/ISSUE-TIERS.md
@@ -0,0 +1,36 @@
+# Issue template tiers
+
+Read this before you file a handoff or backlog issue with a template (rule 10 of `~/.claude/CLAUDE.md`). It tells you which template to copy. The tier follows how complex and how wide the work is. It never follows how many decisions the issue holds: ten very simple decisions need no template, and one very complex decision needs the Full template.
+
+## How to score
+
+Score each decision of the issue on its own with the seven factors below, 0 to 3 each. If the text does not say, take the higher of the two nearest anchors and note the gap.
+
+| Factor | What it measures | 0 | 3 |
+|---|---|---|---|
+| Size | Hours of active work, summed per piece | up to 1 hour | over 16 hours |
+| Breadth | Areas of the repository the work edits, adds, moves or deletes files in (tests, `.dev/` and root files never count) | no area | four or more areas |
+| Unknowns | Share of causes, answers or methods not yet verified | everything verified | over three quarters unverified, or nobody knows how to find out |
+| Consequence | Harm if the work is wrong, and how hard it is to undo | a revert undoes it and touches nobody else | loses data, opens a security hole, spends real money or cannot be undone (1: rework for the doer or a reviewer; 2: reaches other people, is hard to undo, or is a small outward action or spend) |
+| Coupling | Links to other work: blocked-by links, overlapping issues and pull requests | stands alone | four or more links, blocked by unfinished work, or a fixed order with other work |
+| Authority | Who must decide beyond the normal review | the doer decides | the owner and another person or outside party must agree, or the decision changes a rule that binds others (1: one named person outside the review; 2: the owner chooses or approves) |
+| Options | Credible alternatives and how close they are | one credible way | four or more ways, or close ways that cannot be compared without a trial (1: two ways, one clearly better; 2: two or three close ways) |
+
+Size anchors: 1 is over 1 and up to 4 hours; 2 is over 4 and up to 16 hours. Breadth: 1 is one area; 2 is two or three. Unknowns: 1 is under a quarter unverified; 2 is a quarter to three quarters.
+
+## The tier
+
+The tier of the issue is the highest tier any one of its decisions reaches. The number of decisions never raises it. Read the rows from the top; the first row whose condition holds wins, and Full takes everything the rows above it leave.
+
+| Tier | Scores of the highest-scoring decision | What it means | Template to copy |
+|---|---|---|---|
+| None | Sum 3 or less, and Consequence 0, and Authority 1 or less | A sentence in the issue is enough | none |
+| Lite | Sum 6 or less, and Consequence 1 or less, and Authority 1 or less | One short block: the question, the pick, the reason | `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent, `~/.claude/ISSUE-BACKLOG.md` for parked work |
+| Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason | `~/.claude/ISSUE-STANDARD.md` |
+| Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | Each decision gets its own card with options, evidence and a risk line | `~/.claude/ISSUE-FULL.md` |
+
+The cutoffs are provisional: they were fitted on 24 labelled issues and Lite is rarely reached from the text alone. Treat a computed tier as a first estimate, and go one tier up when you are unsure.
+
+## How to use the template
+
+Copy the file to a temporary file, fill every section in the copy, and run `gh issue create --title "<title>" --body-file <the copy>`. Never edit the installed template. Nothing is posted, pushed or merged without the owner's typed go in chat.

diff --git a/src/superclaude/cli/install_core.py b/src/superclaude/cli/install_core.py
index fc2edc9ba..c77eb25e5 100644
--- a/src/superclaude/cli/install_core.py
+++ b/src/superclaude/cli/install_core.py
@@ -24,6 +24,7 @@ KNOWN_CORE_FILES = frozenset(
         "ISSUE-FULL.md",
         "ISSUE-HANDOFF.md",
         "ISSUE-STANDARD.md",
+        "ISSUE-TIERS.md",
         "PRINCIPLES.md",
         "RESEARCH_CONFIG.md",
         "RULES.md",

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index 34ed48bf1..fed384e05 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -179,6 +179,63 @@ def test_full_file_guide_and_judge_changes():
     assert text.index("## Done when") < 20_000
 
 
+_FACTORS = (
+    "Size",
+    "Breadth",
+    "Unknowns",
+    "Consequence",
+    "Coupling",
+    "Authority",
+    "Options",
+)
+
+
+def test_tiers_file_is_shipped_installed_and_names_no_forbidden_text(tmp_path):
+    name = "ISSUE-TIERS.md"
+    assert name in install_core.list_core_files()
+    assert name in install_core.KNOWN_CORE_FILES
+    ok, message = install_core.install_core_files(target_path=tmp_path / ".claude")
+    assert ok, message
+    assert (tmp_path / ".claude" / name).read_bytes() == (_CORE / name).read_bytes()
+    text = (_CORE / name).read_text(encoding="utf-8")
+    assert [bad for bad in _FORBIDDEN_TEXT if bad in text.lower()] == []
+    assert "src/superclaude/" not in text and "/home/" not in text
+    assert "<!-- issue-template:" not in text  # guidance, not a body to copy
+
+
+def test_tiers_file_names_the_factors_the_tiers_and_the_templates():
+    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
+    for factor in _FACTORS:
+        assert f"| {factor} |" in text, factor
+    for tier in ("None", "Lite", "Standard", "Full"):
+        assert f"| {tier} |" in text, tier
+    for template in (
+        "~/.claude/ISSUE-HANDOFF.md",
+        "~/.claude/ISSUE-BACKLOG.md",
+        "~/.claude/ISSUE-STANDARD.md",
+        "~/.claude/ISSUE-FULL.md",
+    ):
+        assert template in text, template
+    assert "The number of decisions never raises it." in text
+    assert "go one tier up when you are unsure" in text
+
+
+def test_tiers_file_table_matches_the_complexity_framework():
+    """The shipped table must carry the same cutoffs as docs/reference/complexity-framework.md."""
+    shipped = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
+    framework = (_REPO / "docs/reference/complexity-framework.md").read_text(
+        encoding="utf-8"
+    )
+    for condition in (
+        "Sum 3 or less, and Consequence 0, and Authority 1 or less",
+        "Sum 6 or less, and Consequence 1 or less, and Authority 1 or less",
+        "Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more)",
+        "Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more",
+    ):
+        assert condition in shipped
+        assert condition in framework
+
+
 def test_claude_md_has_exactly_one_issue_rule_line():
     all_lines = _CLAUDE.read_text(encoding="utf-8").splitlines()
     hits = [i for i, line in enumerate(all_lines) if "gh issue create" in line]


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of KNOWN_CORE_FILES are tests/cli/test_how_we_work_install.py and install_core.list_installed_core_files; the file is installed by the existing *.md glob. The stubs and the Standard and Full files already name ~/.claude/ISSUE-TIERS.md. Compare the table rows with docs/reference/complexity-framework.md lines 356-369 and with the tier table in the task source. Test run: 89 passed for tests/cli/test_issue_body_templates.py, tests/cli/test_how_we_work_install.py and tests/commands/test_issue_command.py.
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
