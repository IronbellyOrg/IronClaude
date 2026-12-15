12d35edc0b3f78f25caf124203f93afe2900f4ca
Review one task for spec compliance.

Task brief: ## Task 12: Give the command STOP rules, matching boundaries and a command test

Depends on: Task 9

Edit `src/superclaude/commands/post-release.md` and create `tests/commands/test_post_release_command.py` copying `tests/commands/test_release_command.py:80-91` and `:138-160`. Add `## STOP rules (checked before Activation)` (print the usage block and stop, with no write, for: no version, an unknown flag, a repeated flag, a flag with no value). Make `## Boundaries` match the skill's Will and Will Not (the VM, install, commit and pull request actions need confirmation; no fabricated coverage; no write before the consolidated plan; never a worker, no `--unattended`). Name `/sc:release` (the step before it) in Related Commands. Remove the history and installer-internals bullets (the "standalone post-release-update skill" and the bare-name directory paragraph). Keep the command's frontmatter `allowed-tools` and its Activation text unchanged, and add no flag.

Acceptance criteria:
- The command test checks: the STOP rules section comes before Activation and names the four stop cases; the Boundaries Will Not phrases appear in both the command and the skill (parity, by phrase); "never a worker" is present and there is no `## Unattended mode` and no `--unattended`; `/sc:release` is named; the command has no `src/superclaude/` path; `--base` is still absent.
- `uv run pytest tests/commands/test_post_release_command.py tests/unit/test_cli_install.py -q` fails against the old command and passes against the new one, and the wiring suite strings of PRC1, PRC2, PRC4 and PRC5 in `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` still hold (checked by running the four commands in that suite's prompts by hand).

AC ids: T12.AC1, T12.AC2
T12.AC1 = The command test checks: the STOP rules section comes before Activation and names the four stop cases; the Boundaries Will Not phrases appear in both the command and the skill (parity, by phrase); "never a worker" is present and there is no `## Unattended mode` and no `--unattended`; `/sc:release` is named; the command has no `src/superclaude/` path; `--base` is still absent.
T12.AC2 = `uv run pytest tests/commands/test_post_release_command.py tests/unit/test_cli_install.py -q` fails against the old command and passes against the new one, and the wiring suite strings of PRC1, PRC2, PRC4 and PRC5 in `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` still hold (checked by running the four commands in that suite's prompts by hand).
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 12d35edc0b3f78f25caf124203f93afe2900f4ca
Diff against the start snapshot: 
diff --git a/src/superclaude/commands/post-release.md b/src/superclaude/commands/post-release.md
index 368d3644d..2a680494a 100644
--- a/src/superclaude/commands/post-release.md
+++ b/src/superclaude/commands/post-release.md
@@ -43,6 +43,10 @@ Drives three workstreams over the tagged release, each following **scan → cons
 
 Auto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit** (not the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.
 
+## STOP rules (checked before Activation)
+
+Print the usage block and stop, with no write, for: no `<version>`; an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory).
+
 ## Examples
 
 ### Ground-up first run
@@ -75,11 +79,15 @@ The full behavioral specification is in the protocol skill.
 **Will Not:**
 
 - Contain the three-workstream protocol body, lazy ref-loading instructions, return-contract fields, or the `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` machine-readable headers — those live only in the protocol skill.
-- Advertise a standalone post-release-update skill.
-- Rename the protocol skill directory to bare `sc-post-release`. The protocol skill MUST live at `sc-post-release-protocol` (the Activation handoff above targets `sc:post-release-protocol`); the installer's `_has_corresponding_command` in `src/superclaude/cli/install_skills.py` strips only the `sc-` prefix, so a bare `sc-post-release` would be silently skipped as "served by the `post-release` command" and never installed standalone.
+- Fabricate coverage, expected results, or an e2e pass; mark a workstream "done" without evidence.
+- Write source/docs/scripts before the consolidated-plan gate (the two stub output files are the one named exception), or let a read-only scanner mutate the repo.
+- Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).
+- Stage a host repo's machine-generated / sync-output directories, retarget a PR at anything other than the repo's own `origin`, or write secrets into any artifact.
+- Run as a worker. This command is never a worker command: it is on the never-as-worker list and runs only in a person's own session.
 
 ## Related Commands
 
 | Command | Integration | Usage |
 |---------|-------------|-------|
+| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |
 | `Skill sc:post-release-protocol` | Activation target | Full Wave 0–5 post-release protocol |
diff --git a/tests/commands/test_post_release_command.py b/tests/commands/test_post_release_command.py
new file mode 100644
index 000000000..9eee17e18
--- /dev/null
+++ b/tests/commands/test_post_release_command.py
@@ -0,0 +1,122 @@
+"""Static tests for the /sc:post-release command file (issue 1386, findings N2 and B1).
+
+Enforcement type: STATIC (command file text), modelled on test_release_command.py. The command is
+the interface only; the protocol is in the skill, and the Boundaries of the two must agree.
+"""
+
+import re
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[2]
+COMMAND = ROOT / "src/superclaude/commands/post-release.md"
+SKILL = ROOT / "src/superclaude/skills/sc-post-release-protocol/SKILL.md"
+
+OPTION_ROWS = ["<version>", "--output"]
+# Verbs that change a repository or GitHub: the command text names none of them.
+WRITE_VERBS = ("git add", "git commit", "git push", "git tag", "gh pr create")
+
+
+def _text() -> str:
+    return COMMAND.read_text(encoding="utf-8")
+
+
+def _skill() -> str:
+    return SKILL.read_text(encoding="utf-8")
+
+
+def _frontmatter() -> dict:
+    head = _text().split("\n---\n", 1)[0]
+    assert head.startswith("---\n")
+    fields = {}
+    for line in head[4:].splitlines():
+        key, _, value = line.partition(":")
+        fields[key.strip()] = value.strip()
+    return fields
+
+
+def _options_first_cells() -> list[str]:
+    section = _text().split("## Options", 1)[1].split("\n## ", 1)[0]
+    cells = []
+    for line in section.splitlines():
+        if not line.startswith("| `"):
+            continue
+        cells.append(line.strip().strip("|").split("|")[0].strip().strip("`"))
+    return cells
+
+
+def _will_not(text: str) -> str:
+    return text.split("**Will Not:**", 1)[1]
+
+
+def test_frontmatter_is_unchanged_and_the_command_adds_no_flag():
+    fields = _frontmatter()
+    assert fields["name"] == "post-release"
+    assert fields["allowed-tools"] == "Read, Glob, Grep, Skill"
+    assert _options_first_cells() == OPTION_ROWS
+
+
+def test_stop_rules_come_before_activation_and_name_the_four_cases():
+    text = _text()
+    stops = text.index("## STOP rules (checked before Activation)")
+    assert stops < text.index("## Activation")
+    rules = text[stops : text.index("\n## ", stops + 1)]
+    for rule in (
+        "no `<version>`",
+        "an unknown flag",
+        "a repeated flag",
+        "a flag with no value",
+    ):
+        assert rule in rules, rule
+    assert "usage block" in rules and "no write" in rules
+
+
+def test_activation_names_the_skill_and_is_blocking():
+    activation = _text().split("## Activation", 1)[1].split("\n## ", 1)[0]
+    assert "> Skill sc:post-release-protocol" in activation
+    assert (
+        "Do NOT proceed with protocol execution using only this command file"
+        in activation
+    )
+
+
+def test_will_not_agrees_with_the_skill_by_phrase():
+    skill, command = _will_not(_skill()), _will_not(_text())
+    for phrase in (
+        "Fabricate coverage, expected results, or an e2e pass",
+        "Write source/docs/scripts before the consolidated-plan gate",
+        "Commit, push, open a PR, provision a VM, or run installs against a shared/real target",
+        "without confirmation",
+        "Stage a host repo's machine-generated / sync-output directories",
+        "retarget a PR at anything other than the repo's own `origin`",
+        "Run as a worker",
+    ):
+        needle = phrase.lower()
+        assert needle in command.lower(), phrase
+        assert needle in skill.lower(), phrase
+
+
+def test_never_a_worker_and_no_unattended_section():
+    text = _text()
+    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
+    assert "never a worker" in text
+    assert "--unattended" not in text
+
+
+def test_related_commands_name_the_release_step_before_it():
+    related = _text().split("## Related Commands", 1)[1]
+    assert "/sc:release" in related
+    assert "Skill sc:post-release-protocol" in related
+
+
+def test_no_source_tree_path_no_write_verb_and_no_base_flag():
+    text = _text()
+    assert "src/superclaude/" not in text
+    assert [verb for verb in WRITE_VERBS if verb in text] == []
+    assert "--base" not in text
+
+
+def test_history_and_installer_internals_are_gone_from_the_command():
+    text = _text()
+    assert "standalone post-release-update" not in text
+    assert "_has_corresponding_command" not in text
+    assert "bare `sc-post-release`" not in text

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
