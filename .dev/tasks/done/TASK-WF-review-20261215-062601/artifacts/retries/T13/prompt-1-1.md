d2ecaa1aa06393b156f97245a5c285cdf093f5cc
Review one task for spec compliance.

Task brief: ## Task 13: Update the changelog and the user docs

Depends on: Task 12

Edit `CHANGELOG.md`: add a blank line before the `### New command: /sc:release-prep` heading that follows the post-release entry (the heading currently touches the list above it), and add under the post-release entry the bullets for this change (the resolver script, run status and schema version 2, stub-first outputs, the never-as-worker decision, the command STOP rules). Edit `docs/user-guide/commands.md` where it describes `/sc:post-release`: state that it is run by a person and never as a worker, that it writes the report and the manifest, and that a run can be resumed by running it again. Check `docs/developer-guide/release-procedure.md` Step 6 and `tests/docs/test_release_procedure.py` and leave both unchanged (finding M6 is already repaired).

Acceptance criteria:
- `CHANGELOG.md` has a blank line before that heading and the new bullets in plain English with no em or en dash.
- `docs/user-guide/commands.md` names the never-as-worker stance for `/sc:post-release`.
- `uv run pytest tests/docs/test_release_procedure.py tests/core/test_how_we_work_routing_table.py tests/commands/test_release_command.py tests/commands/test_release_prep_command.py -q` still passes.

AC ids: T13.AC1, T13.AC2, T13.AC3
T13.AC1 = `CHANGELOG.md` has a blank line before that heading and the new bullets in plain English with no em or en dash.
T13.AC2 = `docs/user-guide/commands.md` names the never-as-worker stance for `/sc:post-release`.
T13.AC3 = `uv run pytest tests/docs/test_release_procedure.py tests/core/test_how_we_work_routing_table.py tests/commands/test_release_command.py tests/commands/test_release_prep_command.py -q` still passes.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: d2ecaa1aa06393b156f97245a5c285cdf093f5cc
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index c38400498..4d0402e7f 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,16 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: /sc:post-release reads its git answers from a script, leaves an honest run status and is never a worker (issue 1386)
+
+- A new helper, `scripts/resolve.py` in the skill folder, answers the git questions the skill text used to describe by hand: `tag` (is the local tag the published tag), `lineage` (is the tag on the default branch, read live from origin), `baseline` (which earlier manifest this run builds on), and `stub` and `finish` (the two output files). Each call prints one `RESOLVE <subcommand> <WORD> key=value ...` line, and the run acts on that word and never re-derives it by hand.
+- A local tag that points at a different commit than origin's now stops the run before any scan or write, with both commits named. The run never moves, retargets or deletes the tag.
+- The report and the manifest are created as `incomplete` stubs right after Wave 2 and are marked `complete` only by `finish`, the last write of the run. A run that stops half way leaves a stub that is never taken as a baseline. A rerun of a finished version writes a `.new` pair beside the finished pair and swaps it in only at `finish`.
+- The manifest is now `schema_version` 2 and has `status` (`incomplete` or `complete`) and `lineage` (`passed`, `failed` or `unverified`). A schema 1 manifest with no status still counts as complete. A complete manifest that records a red install or open gaps is still a valid baseline.
+- Baselines are ordered by version number, with a prerelease such as `v6.2.0-rc.1` below its release. Two manifests with one tag are resolved by the later `generated_at`, then by path. The run says how many commits its checkout is behind the default branch, because newer manifests may be missing.
+- `/sc:post-release` joins the never-as-worker list: it is a person-run command that writes docs and may open a pull request, and it has no `--unattended` mode. The command file now has STOP rules (no version, an unknown flag, a repeated flag, a flag with no value) and Boundaries that match the skill.
+- The skill gains a files table, skill-wide sections after the waves, a complete error table, a pull request guardrail that names the target repository on every command, and a read-only scanner profile (`Read, Grep, Glob`) with the main run saving each returned inventory.
+
 ## [6.3.0] - 2026-12-14
 
 Six new slash commands (`/sc:release-testing`, `/sc:release-prep`, `/sc:coordinator`, `/sc:spec-panel-stoprule`, `/sc:closeout` and `/sc:worktrees`), three new `superclaude` command groups (`asks`, `contract`, `estimate`), six new agents, and a breaking cleanup: nine agents are removed and `/sc:post-release` no longer writes hand-test guides. No 6.2.0 was released: 6.3.0 follows 6.1.0. Read the [6.3.0 release notes](docs/releases/v6.3.0.md) for the summary and the upgrade steps.
@@ -21,6 +31,7 @@ Six new slash commands (`/sc:release-testing`, `/sc:release-prep`, `/sc:coordina
 - Workstreams D and E (the human-run test guides for users and for system operators) are no longer written, and the two guide templates are removed. Release-testing owns the pre-tag test set now. Guide folders written by earlier runs stay where they are as history. `/sc:post-release` now has three workstreams: user docs, technical docs, and install and deploy scripts.
 - A tag is matched by its exact name, and a missing tag stops the run. The route that let a person confirm a run before the tag existed is removed.
 - The additive baseline is the last post-released tag, which is the tag recorded in the previous manifest.
+
 ### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)
 
 - `/sc:release-prep [X.Y.Z] [--pr <n>]` runs the prep phase of a release in a fixed order (version, changelog, release notes, retire data), runs an early check before it commits, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge. With no version it only proposes one and writes nothing; run it again after the merge to get the commit to test.
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index addf8d616..1f760bf82 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -606,6 +606,10 @@ PM Agent:
 /sc:post-release v1.4.1 --output docs/testing/v1.4.1/
 ```
 
+**Who runs it:** a person, in their own session. It is on the never-as-worker list, so a worker agent never runs it, and it has no `--unattended` mode.
+
+**What it writes:** the report (`post-release-report.md`) and the manifest (`post-release-manifest.json`) in the output directory, plus the doc and script changes it makes. Both files exist from the start of a run and say `incomplete` until the last step marks them `complete`, so a run that stops half way leaves a stub that the next run never uses as its baseline. To resume or redo a run, run the same command again: an unfinished stub is replaced, and a finished version gets a `.new` pair that replaces the old pair only at the end.
+
 **MCP servers:** none
 
 ---
diff --git a/tests/docs/test_post_release_docs.py b/tests/docs/test_post_release_docs.py
new file mode 100644
index 000000000..aa0c6a40e
--- /dev/null
+++ b/tests/docs/test_post_release_docs.py
@@ -0,0 +1,70 @@
+"""The changelog entry and the user guide section of /sc:post-release (issue 1386, findings B1, N3).
+
+POST_RELEASE_DOCS_ROOT points the cases at another copy of the docs, for example the files of an
+earlier release read with `git show` into a temporary folder, to see a case fail.
+"""
+
+import os
+import re
+from pathlib import Path
+
+ROOT = Path(
+    os.environ.get("POST_RELEASE_DOCS_ROOT", Path(__file__).resolve().parents[2])
+)
+DASHES = ("\N{EM DASH}", "\N{EN DASH}")
+
+
+def _changelog() -> str:
+    return (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
+
+
+def _unreleased() -> str:
+    text = _changelog()
+    start = text.index("## [Unreleased]")
+    return text[start : text.index("\n## [", start + 1)]
+
+
+def _guide_section() -> str:
+    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
+    start = text.index("### `/sc:post-release` - Post-Release Follow-Through")
+    return text[start : text.index("\n---\n", start)]
+
+
+def test_release_prep_heading_does_not_touch_the_list_above_it():
+    lines = _changelog().splitlines()
+    index = lines.index(
+        "### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)"
+    )
+    assert lines[index - 1] == ""
+
+
+def test_unreleased_entry_names_the_change_in_plain_english():
+    entry = _unreleased()
+    assert "(issue 1386)" in entry
+    for phrase in (
+        "scripts/resolve.py",
+        "`incomplete`",
+        "schema_version` 2",
+        "never a worker",
+        "STOP rules",
+        "`.new` pair",
+    ):
+        assert phrase in entry, phrase
+    assert not [d for d in DASHES if d in entry]
+
+
+def test_user_guide_says_a_person_runs_it_and_it_is_never_a_worker():
+    section = _guide_section()
+    assert "never-as-worker list" in section
+    assert "a person, in their own session" in section
+    assert "no `--unattended` mode" in section
+
+
+def test_user_guide_says_what_it_writes_and_how_a_run_is_resumed():
+    section = _guide_section()
+    assert (
+        "`post-release-report.md`" in section
+        and "`post-release-manifest.json`" in section
+    )
+    assert re.search(r"say `incomplete`", section)
+    assert "run the same command again" in section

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
