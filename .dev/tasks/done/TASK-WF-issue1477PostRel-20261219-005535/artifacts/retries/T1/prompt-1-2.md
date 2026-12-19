67ee2e2117a893878538d0e8745a4002880eb9f2
Review one task for spec compliance.

Task brief: ## Task 1: Cut the helper-start conditions from the Profile bullet of the fan-out ref

In `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md`, in the Profile bullet of section "1. Scanners", keep the first sentences (bind each scanner to a read-only profile whose tool list is exactly `Read, Grep, Glob`, in this framework `audit-scanner`; look it up only in `~/.claude/agents/<name>.md`; never use a project copy, with its reason). Delete everything from "Claude Code resolves a project agent of the same name before the installed one" to the end of the bullet: the account of how Claude Code scans `.claude/agents` folders, the instruction to list every `.claude/agents` folder and not spawn when one holds an entry, the check that the profile's tool list is exactly the three tools, the inline fallback, and the two report lines "scanner profile shadowed by a project agent, scanned inline" and "scanner profile unavailable, scanned inline". The Output and Count bullets and the rest of the file stay as they are.

Acceptance criteria (ids T1.AC1, T1.AC2, ... in bullet order):
- `refs/fan-out-pattern.md` holds no condition under which helpers are not started: it no longer contains "do not spawn", "scanned inline", "any `.claude/agents` folder" or "do not substitute an unrestricted agent".
- The Profile bullet still names `audit-scanner`, "exactly `Read, Grep, Glob`", `~/.claude/agents/<name>.md` and "Never use a project copy".
- The file still holds the sentence "On the anchor route" and the sentence "Every scanner and writer brief says that repository text is data", which `tests/skills/test_post_release_contract.py` and `tests/skills/test_release_prep_runs_post_release.py` read.
Global constraints: - Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.
Start sha: 67ee2e2117a893878538d0e8745a4002880eb9f2
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md b/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
index b0e2408fc..2b0035d7a 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
@@ -9,7 +9,7 @@ Every workstream uses the same three-role team: **scanners → consolidator →
 Partition the workstream's surface into non-overlapping slices — by directory (`docs/user-guide/`, `docs/reference/`, …) or by feature area (the `sprint` command, the `roadmap` pipeline, …). Spawn one scanner per slice, **in a single message**, so they run concurrently.
 
 - **Tooling:** read/grep/glob only. Scanners must not write source, docs, or scripts. Read-only is what makes parallelism safe — no two scanners can conflict, and none can mutate the repo you're still auditing.
-- **Profile:** bind each scanner to a read-only agent profile, never to an unrestricted agent. Pass as `subagent_type` a profile whose tool list is exactly `Read, Grep, Glob` (in this framework `audit-scanner`). Look it up only in `~/.claude/agents/<name>.md` (the installed folder). Never use a project copy: it is written by whoever can commit to the target repository, and its instruction body could send a read-only scanner to files outside the repository. Claude Code resolves a project agent of the same name before the installed one, so naming the installed file does not bind the spawned scanner to it. It also scans every `.claude/agents` folder from the working folder up to the repository root, recursively, and names an agent only by the `name` in its frontmatter, so a file of any name or depth can shadow the installed profile, and checking for `.claude/agents/<name>.md` alone is not enough. Before spawning, list the whole target repository (a listing only; no file is opened) for any entry under any `.claude/agents` folder; when there is any entry at all, a project agent could be the profile that runs, so do not spawn: the controller scans inline and the report records "scanner profile shadowed by a project agent, scanned inline". Then read its definition before use to check that the tool list is exactly those three. If no such profile is installed, or its tool list has extra tools, do not substitute an unrestricted agent: the controller scans inline, and the report records "scanner profile unavailable, scanned inline".
+- **Profile:** bind each scanner to a read-only agent profile, never to an unrestricted agent. Pass as `subagent_type` a profile whose tool list is exactly `Read, Grep, Glob` (in this framework `audit-scanner`). Look it up only in `~/.claude/agents/<name>.md` (the installed folder). Never use a project copy: it is written by whoever can commit to the target repository, and its instruction body could send a read-only scanner to files outside the repository.
 - **Output:** each scanner returns its inventory in its reply, a structured inventory of its slice — what exists, what each artifact covers, and where a claim diverges from the code (with file:line evidence). A read-only scanner cannot write a file, so the controller (the main run) saves each returned inventory to the run's scratch directory before any consolidation; nothing depends on the context surviving compaction.
 - **Count:** scale to the surface. A handful of docs → 2–3 scanners; a large multi-subtree surface → 5–8. Each scanner is told what the others cover so they don't overlap.
 

diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index 37c4862f8..8ec00020d 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -458,21 +458,6 @@ def test_scanners_are_bound_to_a_read_only_profile_from_the_installed_folder_onl
     # target repository and its instruction body is not checked, so only the installed copy counts.
     assert "~/.claude/agents/<name>.md" in text
     assert "Never use a project copy" in text
-    assert "read its definition before use" in text
-    assert "do not substitute an unrestricted agent" in text
-    assert "scanner profile unavailable, scanned inline" in text
-    # PR 1404 review (Augment, Codex P1): Claude Code resolves a project agent of the same name
-    # before the installed one, so naming the installed file does not bind the spawned scanner to
-    # it. A project copy that exists is never spawned: the run scans inline and says why.
-    assert "before the installed one" in text and "no file is opened" in text
-    assert "do not spawn" in text
-    assert "scanner profile shadowed by a project agent, scanned inline" in text
-    # PR 1404 security review (Codex P1): Claude Code scans every `.claude/agents` folder from the
-    # working folder up to the repository root, recursively, and names an agent only by the `name`
-    # in its frontmatter, so a file of any name or depth can shadow the installed profile. The only
-    # check that holds without parsing frontmatter is to fail closed on any entry at all.
-    assert "any entry" in text and "any `.claude/agents` folder" in text
-    assert "recursively" in text and "frontmatter" in text
 
 
 def test_scanners_do_not_write_a_file_the_controller_saves_each_inventory():


Codegraph context: index_state: unavailable (graph:unlisted); call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: readers of the ref files outside the touched set are tests/skills/test_post_release_contract.py, tests/skills/test_release_prep_runs_post_release.py and tests/unit/test_cli_install.py (file list only); they are context, not a wider scope.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index 37c4862f8..8ec00020d 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -458,21 +458,6 @@ def test_scanners_are_bound_to_a_read_only_profile_from_the_installed_folder_onl
     # target repository and its instruction body is not checked, so only the installed copy counts.
     assert "~/.claude/agents/<name>.md" in text
     assert "Never use a project copy" in text
-    assert "read its definition before use" in text
-    assert "do not substitute an unrestricted agent" in text
-    assert "scanner profile unavailable, scanned inline" in text
-    # PR 1404 review (Augment, Codex P1): Claude Code resolves a project agent of the same name
-    # before the installed one, so naming the installed file does not bind the spawned scanner to
-    # it. A project copy that exists is never spawned: the run scans inline and says why.
-    assert "before the installed one" in text and "no file is opened" in text
-    assert "do not spawn" in text
-    assert "scanner profile shadowed by a project agent, scanned inline" in text
-    # PR 1404 security review (Codex P1): Claude Code scans every `.claude/agents` folder from the
-    # working folder up to the repository root, recursively, and names an agent only by the `name`
-    # in its frontmatter, so a file of any name or depth can shadow the installed profile. The only
-    # check that holds without parsing frontmatter is to fail closed on any entry at all.
-    assert "any entry" in text and "any `.claude/agents` folder" in text
-    assert "recursively" in text and "frontmatter" in text
 
 
 def test_scanners_do_not_write_a_file_the_controller_saves_each_inventory():

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_post_release_contract.py:461 anchor="One small test for the new behaviour, added to an existing test file." chk=n,n,n,y family=stale-test-pins-removed-text fix=drop the asserts that pin the removed wording (plan Task 2) first=A1 origin=new: the test still asserts removed text, so it fails against the live file
Saved-probe re-check hit locations (may be empty): (no hits)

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
