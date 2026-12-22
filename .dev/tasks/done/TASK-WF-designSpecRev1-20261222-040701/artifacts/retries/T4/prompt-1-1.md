d615a176944ba40651bea381d3aa3628db008958
Review one task for spec compliance.

Task brief: ## Task 4: Run `make lint` and `make format` through the launcher

Depends on: Task 2

In `Makefile`, add the line `RUFF := scripts/ruff.sh` directly after `SHELL := /bin/bash` (line 2). Change line 50 (target `lint`, which depends on `lint-architecture` at line 48) from `uv run ruff check .` to `$(RUFF) check .`, and line 55 (target `format`) from `uv run ruff format .` to `$(RUFF) format .`. The scope stays the whole repository. Keep the recipe indentation as tabs. The help text at lines 578 and 579 stays.

Covers: REQ-618005

Acceptance criteria:
- `make -n lint` and `make -n format` print the `scripts/ruff.sh check .` and `scripts/ruff.sh format .` command lines, and `grep -n 'uv run ruff' Makefile` prints nothing.
- `make lint` exits 0 in this checkout, where `.venv/bin/ruff` does not exist (ruff 0.17.7 reports "All checks passed!" on the whole repository today).
- The `.PHONY` line and every other target of the Makefile are unchanged.

AC ids (source order):
T4.AC1: `make -n lint` and `make -n format` print the `scripts/ruff.sh check .` and `scripts/ruff.sh format .` command lines, and `grep -n 'uv run ruff' Makefile` prints nothing.
T4.AC2: `make lint` exits 0 in this checkout, where `.venv/bin/ruff` does not exist (ruff 0.17.7 reports "All checks passed!" on the whole repository today).
T4.AC3: The `.PHONY` line and every other target of the Makefile are unchanged.
Global constraints: ## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
Start sha: d615a176944ba40651bea381d3aa3628db008958
Diff against the start snapshot: 
diff --git a/Makefile b/Makefile
index 07957d980..4c0435dc6 100644
--- a/Makefile
+++ b/Makefile
@@ -1,5 +1,6 @@
 .PHONY: install test test-plugin doctor verify verify-deps clean lint format build-plugin sync-plugin-repo sync-dev verify-sync lint-architecture eval-skill reflect-eval reflect-eval-quick sync-cost-profile help
 SHELL := /bin/bash
+RUFF := scripts/ruff.sh
 
 # Installation (local source, editable) - RECOMMENDED
 install:
@@ -47,12 +48,12 @@ verify:
 # Linting
 lint: lint-architecture
 	@echo "Running linter..."
-	uv run ruff check .
+	$(RUFF) check .
 
 # Format code
 format:
 	@echo "Formatting code..."
-	uv run ruff format .
+	$(RUFF) format .
 
 # Clean build artifacts
 clean:
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t4-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t4-checks.log
new file mode 100644
index 000000000..c0bfd216d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t4-checks.log
@@ -0,0 +1,160 @@
+== make -n lint ==
+echo "🔍 Checking architecture policy compliance..."
+errors=0; \
+warnings=0; \
+\
+echo ""; \
+echo "=== Check 1/2: Bidirectional Command ↔ Skill Links ==="; \
+for f in src/superclaude/commands/*.md; do \
+	name=$(basename "$f" .md); \
+	case "$name" in README) continue;; esac; \
+	if grep -q "## Activation" "$f"; then \
+		skill_name="sc-$name-protocol"; \
+		skill_alt="sc-$name"; \
+		if [ -d "src/superclaude/skills/$skill_name" ]; then \
+			echo "  ✅ [Check 1]: $name → $skill_name"; \
+		elif [ -d "src/superclaude/skills/$skill_alt" ]; then \
+			echo "  ✅ [Check 1]: $name → $skill_alt (utility skill; no -protocol suffix)"; \
+		else \
+			echo "  ❌ ERROR [Check 1]: $f has ## Activation but no matching skill dir ($skill_name or $skill_alt)"; \
+			errors=$((errors+1)); \
+		fi; \
+	fi; \
+done; \
+for d in src/superclaude/skills/sc-*-protocol/; do \
+	skill_base=$(basename "$d"); \
+	cmd_name=$(echo "$skill_base" | sed 's/^sc-//' | sed 's/-protocol$//'); \
+	cmd_file="src/superclaude/commands/$cmd_name.md"; \
+	if [ ! -f "$cmd_file" ]; then \
+		echo "  ❌ ERROR [Check 2]: Skill $skill_base has no matching command: $cmd_file"; \
+		errors=$((errors+1)); \
+	else \
+		echo "  ✅ [Check 2]: $skill_base ← $cmd_name.md"; \
+	fi; \
+done; \
+\
+echo ""; \
+echo "=== Check 3/4: Command Size Limits ==="; \
+for f in src/superclaude/commands/*.md; do \
+	name=$(basename "$f"); \
+	case "$name" in README.md) continue;; esac; \
+	lines=$(wc -l < "$f"); \
+	if [ "$lines" -gt 500 ]; then \
+		echo "  ❌ ERROR [Check 4]: $name ($lines lines, hard limit 500)"; \
+		errors=$((errors+1)); \
+	elif [ "$lines" -gt 200 ]; then \
+		echo "  ⚠️  WARN [Check 3]: $name ($lines lines, warn threshold 200)"; \
+		warnings=$((warnings+1)); \
+	fi; \
+done; \
+\
+echo ""; \
+echo "=== Check 6: Activation Section Present (for paired commands) ==="; \
+for d in src/superclaude/skills/sc-*-protocol/; do \
+	skill_base=$(basename "$d"); \
+	cmd_name=$(echo "$skill_base" | sed 's/^sc-//' | sed 's/-protocol$//'); \
+	cmd_file="src/superclaude/commands/$cmd_name.md"; \
+	if [ -f "$cmd_file" ]; then \
+		if grep -q "## Activation" "$cmd_file"; then \
+			echo "  ✅ [Check 6]: $cmd_name.md has ## Activation"; \
+		else \
+			echo "  ❌ ERROR [Check 6]: $cmd_name.md missing ## Activation (paired with $skill_base)"; \
+			errors=$((errors+1)); \
+		fi; \
+	fi; \
+done; \
+\
+echo ""; \
+echo "=== Check 8: Skill Frontmatter Completeness ==="; \
+for skill_md in src/superclaude/skills/sc-*-protocol/SKILL.md; do \
+	for field in "name:" "description:" "allowed-tools:"; do \
+		if ! grep -q "^$field" "$skill_md"; then \
+			echo "  ❌ ERROR [Check 8]: $skill_md missing frontmatter field: $field"; \
+			errors=$((errors+1)); \
+		fi; \
+	done; \
+	echo "  ✅ [Check 8]: $(dirname $skill_md | xargs basename) frontmatter complete"; \
+done; \
+\
+echo ""; \
+echo "=== Check 9: Protocol Naming Consistency ==="; \
+for skill_md in src/superclaude/skills/sc-*-protocol/SKILL.md; do \
+	name_field=$(grep "^name:" "$skill_md" | head -1 | sed 's/^name:[[:space:]]*//' | tr -d ' "'); \
+	if echo "$name_field" | grep -q ".*-protocol$"; then \
+		echo "  ✅ [Check 9]: $name_field ends in -protocol"; \
+	else \
+		echo "  ❌ ERROR [Check 9]: $(dirname $skill_md | xargs basename) SKILL.md name field '$name_field' does not end in -protocol"; \
+		errors=$((errors+1)); \
+	fi; \
+done; \
+\
+echo ""; \
+echo "=== Check 10: Workspace Suffix Blocklist ==="; \
+workspace_hits=0; \
+for d in .claude/skills/*-workspace/; do \
+	[ -d "$d" ] || continue; \
+	name=$(basename "$d"); \
+	echo "  ❌ ERROR [Check 10]: $name — Workspace directories belong under \`.dev/eval-workspaces/\`, not \`.claude/skills/\`."; \
+	errors=$((errors+1)); \
+	workspace_hits=$((workspace_hits+1)); \
+done; \
+if [ "$workspace_hits" -eq 0 ]; then \
+	echo "  ✅ [Check 10]: no *-workspace directories under .claude/skills/"; \
+fi; \
+\
+echo ""; \
+echo "=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ==="; \
+if uv run python -m superclaude.tools.arch_lint \
+	--check-contracts src/superclaude/contracts/__init__.py \
+	--scan-paths src/superclaude/cli/ > /tmp/arch_lint_check11.out 2>&1; then \
+	echo "  ✅ [Check 11]: no contract-constant duplications"; \
+else \
+	cat /tmp/arch_lint_check11.out | sed 's/^/      /'; \
+	errors=$((errors+1)); \
+fi; \
+rm -f /tmp/arch_lint_check11.out; \
+\
+echo ""; \
+echo "=== Checks 5/7: NEEDS DESIGN (skipped) ==="; \
+echo "  ℹ️  Check 5 (inline protocol detection) — pending design"; \
+echo "  ℹ️  Check 7 (activation references correct skill) — pending design"; \
+\
+echo ""; \
+echo "=== Summary ==="; \
+echo "  Errors:   $errors"; \
+echo "  Warnings: $warnings"; \
+if [ "$errors" -gt 0 ]; then \
+	echo "  ❌ FAIL — $errors error(s) found. Fix before proceeding."; \
+	exit 1; \
+else \
+	echo "  ✅ PASS — architecture policy compliant ($warnings warning(s))"; \
+	exit 0; \
+fi
+echo "Running linter..."
+scripts/ruff.sh check .
+== make -n format ==
+echo "Formatting code..."
+scripts/ruff.sh format .
+== uv run ruff in Makefile (expect none) ==
+grep exit=1 (1 means none)
+== .venv/bin/ruff present? ==
+ls: cannot access '.venv/bin/ruff': No such file or directory
+== make lint ==
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+make lint rc=0
+== .PHONY line ==
+.PHONY: install test test-plugin doctor verify verify-deps clean lint format build-plugin sync-plugin-repo sync-dev verify-sync lint-architecture eval-skill reflect-eval reflect-eval-quick sync-cost-profile help

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol definition, signature or behaviour was changed by this task, so there is no dependent to list.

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
