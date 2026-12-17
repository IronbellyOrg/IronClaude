2ea28fdfab632f73eadde8add6ba4e859be0ce78
Review one task for spec compliance.

Task brief: ## Task 8: Replace the Wave 0 and Wave 1 prose with script calls and add stub-first

Depends on: Task 3, Task 7

Edit `src/superclaude/skills/sc-post-release-protocol/SKILL.md`. In Wave 0 replace the tag-lookup bullet (line 69) and the previous-tag bullet (line 74) with calls to `uv run --no-project python "<skill base>/scripts/resolve.py" tag <version>` and `baseline <version> --output <dir>` and the decision each result word causes: `TAG_MISSING` stops with the existing sentence and lists the `similar` names; `TAG_LOCAL_ONLY` stops with "tag exists only locally"; `TAG_UNREACHABLE` stops with "tag not found locally and origin could not be reached"; `TAG_DIFFERS` stops before any scan or write with a named finding that gives both commits and never retargets, moves or deletes the tag; `TAG_BAD_NAME` stops; `TAG_ORIGIN_ONLY`, `TAG_OK` and `TAG_LOCAL_UNVERIFIED` continue (the last records the lineage as unverified). Keep the WARN bullet that says "then continue, anchored to the tag". Split the 2,301-character Wave 1 paragraph into short steps: anchor the scan to the tagged commit (a `git show`, `git ls-tree` or temporary checkout removed with `git worktree remove`); call `lineage`; act on `PASSED`, `FAILED` (release-integrity finding, the `contains` list, the "may not yet have been merged back" sentence) and `UNVERIFIED` (the reason, never reported as passed); and the metadata check. State the helper rule: a script result word is authoritative and the run never re-derives it by hand. Wave 1's mode detection calls `baseline`, states `behind` and the search places, and prefers ground-up when in genuine doubt. Add stub-first: at the end of Wave 2, when the RUN header is written, run `stub`; Wave 5 fills both files in place and runs `finish` last. Add the abort rule of N5: a stop before `audit.log` is open writes nothing to the file and is stated in chat only.

Acceptance criteria:
- SKILL.md names `resolve.py` with each subcommand, every result word above, the helper rule, the `stub` call at the end of Wave 2 and the `finish` call in Wave 5; the old single paragraph is gone and Wave 1 is a list of separate steps, each found by a test through its own words (no test measures a length).
- The pre-existing sentences the sibling tests read survive in substance: "No tag `<version>` found locally or on origin", "tag exists only locally", "origin could not be reached", the WARN line ending "then continue, anchored to the tag", "unverified", `git ls-remote --symref origin HEAD`.
- No branch name literal appears in the Wave 1 text.

AC ids: T8.AC1, T8.AC2, T8.AC3
T8.AC1 = SKILL.md names `resolve.py` with each subcommand, every result word above, the helper rule, the `stub` call at the end of Wave 2 and the `finish` call in Wave 5; the old single paragraph is gone and Wave 1 is a list of separate steps, each found by a test through its own words (no test measures a length).
T8.AC2 = The pre-existing sentences the sibling tests read survive in substance: "No tag `<version>` found locally or on origin", "tag exists only locally", "origin could not be reached", the WARN line ending "then continue, anchored to the tag", "unverified", `git ls-remote --symref origin HEAD`.
T8.AC3 = No branch name literal appears in the Wave 1 text.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 2ea28fdfab632f73eadde8add6ba4e859be0ce78
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 6e4e19431..4c227b9df 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -19,7 +19,7 @@ throwaway venv, `docker`/`compose` for a service, `go build`/`make` for a Go bin
 or install scripts on a deploy VM. That surface can't be enumerated ahead of time, so a
 narrowed Bash allowlist would break the skill's core "prove it installs" guarantee.
 The safety boundary that matters here is behavioral: scanners are read-only, all
-file creation is gated behind the consolidated plan, and outward-facing/hard-to-reverse
+file creation is gated behind the consolidated plan (the two stub output files of Wave 2 are the one named exception), and outward-facing/hard-to-reverse
 actions are confirmed first (see Boundaries + Guardrails).
 -->
 
@@ -66,12 +66,26 @@ Three design choices make this reliable rather than theatrical:
 
 **Resolve inputs:**
 
-- **Required:** `<version>` (e.g. `v1.4.1`). Resolve its tag by exact name only, with the leading `v` if the tag has one: `git check-ref-format refs/tags/<version>` must pass, then run both lookups, `git tag --list -- <version>` and the read-only `git ls-remote --tags origin refs/tags/<version>`; a hit of either counts as found, and an `ls-remote` hit counts only when the printed ref is exactly `refs/tags/<version>` (the query matches by tail). A partial or substring name never counts: if only longer names start with it, list them and STOP, never pick one. Do not fetch in this wave.
+- **The helper decides the git questions.** `scripts/resolve.py` in this skill's folder answers them. `<skill base>` is that folder: `~/.claude/skills/sc-post-release-protocol` when installed, else the project copy `.claude/skills/sc-post-release-protocol`. Every call is `uv run --no-project python "<skill base>/scripts/resolve.py" <subcommand> ...` and prints one line, `RESOLVE <subcommand> <WORD> key=value ...`. A result word of the script is authoritative: the run acts on it and never re-derives by hand what the script decided (no second `git` lookup of the same fact, no overriding its word).
+- **Required:** `<version>` (e.g. `v1.4.1`). Resolve its tag with `uv run --no-project python "<skill base>/scripts/resolve.py" tag <version>`. The script matches the tag by exact name only (the leading `v` included), checks the name with `git check-ref-format`, looks the tag up locally and on origin with the read-only `git ls-remote --tags origin`, compares the two by commit, and fetches nothing. Act on the word it prints:
+
+| Word | What the run does |
+|---|---|
+| `TAG_OK` | Continue: local and origin name the same commit. |
+| `TAG_ORIGIN_ONLY` | Continue: Wave 1 fetches that one tag, by itself. |
+| `TAG_LOCAL_UNVERIFIED` | Continue, but origin could not be reached, so the tag is checked against the local copy only: record the lineage as unverified. |
+| `TAG_MISSING` | STOP and say: "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." A partial name never counts: when the line carries `similar`, list those longer names that merely start with `<version>` and never pick one. |
+| `TAG_LOCAL_ONLY` | STOP with "tag exists only locally": origin answered and lacks it. |
+| `TAG_UNREACHABLE` | STOP with "tag not found locally and origin could not be reached". |
+| `TAG_DIFFERS` | STOP before any scan or write, with a named release-integrity finding that gives both commits (`local_commit` and `origin_commit`): the local tag is not the published tag, so a scan would document the wrong code. The run and its agents never retarget, move or delete the tag; which commit is right is the owner's decision. |
+| `TAG_BAD_NAME` | STOP: `<version>` is not a valid tag name. |
+
 - **STOP** if no `<version>` argument is given — the protocol has no target release to work from.
-- **STOP** if `<version>` resolves to no tag locally or on origin: say "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." If origin answered and lacks a tag that exists locally, STOP with "tag exists only locally"; if origin could not be reached and the tag is not local, STOP with "tag not found locally and origin could not be reached".
+- **STOP** if the helper cannot run: `uv` is not installed, or `scripts/resolve.py` is missing, or it prints no `RESOLVE` line. Say which. Tag identity, lineage, the baseline and the stub are never decided by hand instead.
+- **Before `audit.log` is open** a stop writes nothing: every STOP of this wave leaves no `audit.log`, no stub and no new directory, and is stated in chat only. Once `audit.log` is open (the end of this wave), a stop appends the final aborted line (see "audit.log lifecycle").
 - **WARN** (and record as a release-integrity finding) if the resolved tag is not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag — then continue, anchored to the tag.
 - **WARN** if the output-directory convention is ambiguous — confirm, else use the default and state where artifacts landed.
-- **Detect previous release tag** (for additive mode): among prior manifests that name a `tag` (searched as in Wave 1), take the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field). Read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`. If none exists, there is no baseline and the run is ground-up.
+- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir>` (Wave 1 calls it again with the default branch). Among prior manifests that name a `tag` it takes the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field); only a manifest whose `status` is `complete` can be a baseline (`refs/additive-diff.md`, "Which manifest is a baseline"). `FOUND tag=<t> path=<p>`: read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`. `NONE`: there is no baseline and the run is ground-up.
 - **Locate release artifacts** for this version: PRD/TDD/spec under the discovered release directory (commonly `.dev/releases/current/<version>/` or `.dev/releases/complete/<version>/`), plus `CHANGELOG.md` and `RELEASES.md` if present. Release dirs may be **tag-fuzzy** — a dir named `v1.3` for tag `v1.3.0`, or `v1-MVP` for the first GA — and may all live under `current/` (no `complete/`). If no per-version dir maps to the tag, treat `CHANGELOG.md` + `RELEASES.md` (and the version's section within them) as the release-intent source rather than assuming there is none.
 
 **Golden-rule honesty discipline:** acknowledge up front (load `refs/golden-rule-evidence.md` once) that this protocol never fabricates coverage, expected results, or an e2e pass; a documented gap is a correct outcome.
@@ -86,21 +100,26 @@ Three design choices make this reliable rather than theatrical:
 
 **Entry criteria:** the raw `<version>` argument has been validated in Wave 0.
 
-**Anchor the scan to the tagged commit.** Once the tag is resolved, read the release's code surface **at that tag** — e.g. `git show <tag>:<path>`, `git ls-tree <tag>`, or a `git worktree add` / `git archive` checkout of the tag — rather than the current working tree. Such a checkout is made in a temporary directory and removed with `git worktree remove` after the scan. Confirm the tag actually belongs to the release lineage. Resolve the default branch `<default-branch>` live with `git ls-remote --symref origin HEAD` (the `ref: refs/heads/<name>` line gives `<name>`); only when that call cannot reach the remote, fall back to `git symbolic-ref refs/remotes/origin/HEAD`, which can be stale. Record the value and which source gave it. Then run `git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags` (an explicit mapping, because `remote.origin.fetch` can leave that branch out and its tracking ref stale or absent) and `git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>`; never compare against a bare local branch name, which can be far behind its remote. If the fetch fails or the value came from the fallback, report the ancestry check as **unverified**, never as passed. If the tag is **not** an ancestor of the mainline, or the tree's version metadata disagrees with the tag, treat that as a release-integrity finding and report it before proceeding; with the finding, first refresh every remote branch ref with `git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'` (the earlier fetch got only the default branch; this explicit mapping does not depend on `remote.origin.fetch`, which a single-branch clone narrows, and `--prune` drops the tracking refs of branches deleted on the remote; it has no `--tags` because with `--prune` that would also delete local tags the remote lacks; if this one fails, say the list may be incomplete), then list the remote branches that contain the tag (`git branch -r --contains <tag>`, without the `origin/HEAD ->` alias line, at most 10, say when the list is cut off; when none: "no remote branch contains `<tag>`") and say that the release branch may not yet have been merged back into the default branch and should be merged back by pull request. Never hard-code a branch name.
+Work through these steps in order. Each is a separate decision, and the script answers the git questions (the helper rule is in Wave 0).
 
-**The tag must be local after the fetch.** If `<version>` is not in `git tag --list` after the fetch above, STOP.
+1. **Anchor the scan to the tagged commit.** Read the release's code surface **at the tag**, never in the current working tree, which can be ahead of or behind the release: `git show <tag>:<path>`, `git ls-tree <tag>`, or a checkout of the tag in a temporary directory (`git worktree add`, or `git archive`). Remove such a checkout with `git worktree remove` after the scan.
+2. **Check the lineage.** Call `uv run --no-project python "<skill base>/scripts/resolve.py" lineage <version>`. It reads the default branch live with `git ls-remote --symref origin HEAD`; only when origin cannot be reached does it fall back to `git symbolic-ref refs/remotes/origin/HEAD`, which can be stale. It fetches that one branch into `refs/remotes/origin/<default-branch>` with an explicit mapping (and the tag by itself when only origin has it, never with `--tags`), then tests whether the tag's commit is an ancestor of that remote ref. It never compares against a bare local branch name, which can be far behind its remote. Record `default_branch=` and `source=` (`live` or `fallback`) from its line, and act on its word:
+   - `PASSED`: the tag is on the default branch. Record the lineage as `passed`.
+   - `FAILED`: a release-integrity finding, reported before proceeding. The line carries `contains=`, the remote branches that contain the tag (at most 10; `truncated=yes` when the list is cut off; `none` when no branch has it) and `refresh=` (`failed` means the list may be incomplete). Say that the release branch may not yet have been merged back into the default branch and should be merged back by pull request, and when `contains=none` say "no remote branch contains `<tag>`". Record the lineage as `failed` and go on from the tag.
+   - `UNVERIFIED`: the check could not be made. Record the lineage as `unverified`, state the `reason=` (`fetch-failed`, `fallback-default-branch`, `no-default-branch`, `ancestry-check-failed` or `tag-not-local`) and any `fetch_error=`, and never report it as passed. Every reason goes on except `tag-not-local`, which is step 3.
+3. **The tag must be local after the fetch.** If `lineage` reports `UNVERIFIED` with `reason=tag-not-local` (the tag is still not in `git tag --list` after the fetch), STOP: the run cannot anchor a scan to a tag it does not have.
+4. **Check the version metadata.** Read the version fields of the packaging manifests at the tag (`git show <tag>:<path>`) and in the working tree, and compare them with `<version>`. A disagreement is a release-integrity finding, reported before proceeding; the run goes on from the tag.
 
 ### Two run modes (auto-detect — do not ask)
 
-Detect the mode from whether a prior manifest exists for this repo. Search these locations; rank manifests by their tag, highest first, and skip any manifest that names no tag when choosing the baseline:
-`.dev/releases/**/post-release-manifest.json`, `docs/testing/**/post-release-manifest.json`, and any `post-release-manifest.json` under the discovered release directory.
+Detect the mode from whether a usable earlier manifest exists for this repo. Call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir> --default-branch <default-branch>`, with the `default_branch=` of step 2 (add `--also <release-dir>` for each discovered release directory, which can hold a manifest too). It searches `.dev/releases/**`, `docs/testing/**`, the output directory and each `--also` directory for `post-release-manifest.json`, skips a manifest that names no tag, is broken or is `incomplete`, and counts what it skipped (`skipped_incomplete`, `skipped_no_tag`, `skipped_bad_json`, `skipped_unordered`). Its answer replaces the one from Wave 0; only `behind` can differ.
 
-- **Ground-up (first run)** — no prior manifest names a tag below `<version>`. Treat the whole external surface as needing a from-scratch pass across all three workstreams.
-- **Additive (subsequent runs)** — a prior manifest names a tag below `<version>`. Compute the delta between that baseline tag and this one and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure — how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest — is in `refs/additive-diff.md`.
+- **Ground-up (first run)** — `NONE`: no complete manifest names a tag below `<version>`. Treat the whole external surface as needing a from-scratch pass across all three workstreams.
+- **Additive (subsequent runs)** — `FOUND`: a complete manifest names a tag below `<version>`. Compute the delta between that baseline tag and this one and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure — how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest — is in `refs/additive-diff.md`.
 
-State the detected mode and the evidence for it (found manifest path, or "none found → ground-up") in the report's header. When in genuine doubt, prefer ground-up for a workstream (a full pass is safe; a skipped delta is a silent gap).
+`behind=<n>` is how many commits `refs/remotes/origin/<default-branch>` has that this checkout's `HEAD` lacks. When it is more than 0, newer manifests may exist on the default branch that this checkout cannot see (typical when the run starts from an old branch): say so in the report header. `behind=unknown` means the count could not be made: say that instead. State the detected mode and the evidence for it (the `path=` of the manifest, or `NONE` with its `reason=` → ground-up) in the report's header, with the skipped counts. When in genuine doubt, prefer ground-up for a workstream (a full pass is safe; a skipped delta is a silent gap).
 
-**Output:** resolved tag + default branch (resolved live, with its source) + chosen run-mode (ground-up vs additive) + located release artifacts.
+**Output:** resolved tag + default branch (resolved live, with its source) + chosen run-mode (ground-up vs additive) + located release artifacts + the lineage result (`passed`, `failed` or `unverified`).
 
 **Exit criteria:** tag anchored, default branch resolved and its source recorded, run-mode ground-up vs additive chosen with stated evidence, release artifacts located.
 
@@ -133,9 +152,13 @@ The install surface is classified into one of four classes, **decided from disco
 
 Record the chosen class and the evidence in the manifest and report.
 
-**Output:** discovery-glob coverage across A/B/C surfaces + the classified install-surface class.
+### Stub the two output files (the one write before the consolidated plan)
+
+When the RUN header is written, right after this wave, run `uv run --no-project python "<skill base>/scripts/resolve.py" stub <version> --dir <output-dir> --templates <skill base>/templates`. It creates `post-release-report.md` and `post-release-manifest.json` from the templates, with the version and tag filled in and the run status `incomplete` (`Status: incomplete` as the report's first line, `"status": "incomplete"` in the manifest). A run that stops half way therefore leaves a stub that is never a baseline. If a complete manifest for this version already exists in the output directory (a rerun), the script writes the pair as `post-release-manifest.json.new` and `post-release-report.md.new` instead (`mode=beside`) and leaves the finished pair untouched until `finish` in Wave 5. A `REFUSED` word (`template-missing`, `template-invalid` or `existing-manifest-not-replaceable`) stops the run with its `reason`. The stub is the one named exception to "no file is written before the consolidated plan".
 
-**Exit criteria:** the four install-surface classes have been considered and one chosen with stated evidence; every surface either located or honestly recorded as absent.
+**Output:** discovery-glob coverage across A/B/C surfaces + the classified install-surface class + the stub pair (or the `.new` pair of a rerun).
+
+**Exit criteria:** the four install-surface classes have been considered and one chosen with stated evidence; every surface either located or honestly recorded as absent; the stub pair exists with status `incomplete`.
 
 ---
 
@@ -220,6 +243,10 @@ Keep only the ref(s) for the current phase in context (progressive disclosure /
 
 Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went.
 
+### Finish the run
+
+Fill the report and the manifest in place (the stub pair, or the `.new` pair when the stub said `mode=beside`); the RESULT header is the first HTML-comment block of the report, below its status line. Then run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`.
+
 ### audit.log lifecycle
 
 `<output-dir>/audit.log` is the durable, machine-readable record of every `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` emission across runs of this protocol against the same output directory.
@@ -227,7 +254,7 @@ Confirm the exact output directory with the user if the repo's convention is amb
 - **Creation** — once `<output-dir>` is resolved in Wave 0, open `<output-dir>/audit.log` in **append mode** (`>>`). If the output dir is not writable, fail loudly at that point (this is a hard error in Wave 0, not a deferred one — a non-writable audit sink must block the run, since every later header emission depends on it).
 - **RUN line** — the RUN header is appended as the first `SC:POST-RELEASE:RUN` line in the file (it is the first run against this dir, or appends after any prior run's lines).
 - **RESULT line** — the RESULT header is appended as the last matching `SC:POST-RELEASE:RESULT` line for this run.
-- **Aborted runs** — on a non-zero exit / abort before RESULT, append a final `{wave: exit, status: aborted, reason}` line so the audit log records why the run did not reach RESULT.
+- **Aborted runs** — on a non-zero exit / abort before RESULT, append a final `{wave: exit, status: aborted, reason}` line so the audit log records why the run did not reach RESULT. A stop before this file is open (every stop of Wave 0) writes nothing to it and is stated in chat only.
 - **Chat-side mirroring** — the chat-side RUN/RESULT messages mirror the first and last matching audit.log lines for this run (the chat is the authoritative channel; the file is durable evidence).
 
 ### Machine-readable headers
@@ -332,7 +359,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 **Will Not:**
 
 - Fabricate coverage, expected results, or an e2e pass; mark a workstream "done" without evidence.
-- Write source/docs/scripts before the consolidated-plan gate, or let a read-only scanner mutate the repo.
+- Write source/docs/scripts before the consolidated-plan gate (the two stub output files of Wave 2 are the one named exception), or let a read-only scanner mutate the repo.
 - Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).
 - Stage a host repo's machine-generated / sync-output directories, retarget a PR at anything other than the repo's own `origin`, or write secrets into any artifact.
 
diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index ed4aa92ce..8ac03da43 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -9,8 +9,6 @@ import json
 import re
 from pathlib import Path
 
-import pytest
-
 _SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
 _SKILL = _SRC / "skills" / "sc-post-release-protocol" / "SKILL.md"
 _COMMAND = _SRC / "commands" / "post-release.md"
@@ -58,33 +56,15 @@ def _line_starting(prefix: str) -> str:
     return line
 
 
-def _paragraph() -> str:
-    return _line_starting("**Anchor the scan to the tagged commit.**")
-
-
 def _guardrails() -> str:
     text = "\n".join(_lines())
     return text[text.index("## Guardrails") :]
 
 
-@pytest.mark.parametrize(
-    "required",
-    [
-        "git ls-remote --symref origin HEAD",
-        "git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags",
-        "git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>",
-        "unverified",
-        "git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'",
-        "git branch -r --contains <tag>",
-    ],
-)
-def test_paragraph_names_live_resolution_and_remote_check(required):
-    assert required in _paragraph()
-
-
-def test_inventory_fetch_prunes_but_never_with_tags():
-    # `git fetch --prune --tags` would delete local tags the remote lacks.
-    assert "--prune '+refs/heads/*:refs/remotes/origin/*' --tags" not in _paragraph()
+# The wording pins of the old one-paragraph lineage check are retired: the git steps now run in
+# scripts/resolve.py and are tested against real repositories in test_post_release_resolve.py
+# (explicit fetch mapping, no --tags, a local tag the remote lacks survives the refresh). The
+# decisions the skill text hands to the run are pinned in test_post_release_contract.py.
 
 
 def test_old_local_branch_comparison_is_gone():
@@ -92,11 +72,6 @@ def test_old_local_branch_comparison_is_gone():
     assert "git merge-base --is-ancestor <tag> <default-branch>" not in text
 
 
-def test_paragraph_names_no_branch():
-    # The word "mainline" is allowed; a literal branch name is not.
-    assert re.search(r"\b(main|master|integration)\b", _paragraph()) is None
-
-
 def test_output_and_exit_lines_say_resolved_with_source():
     output = _line_starting("**Output:** resolved tag")
     exit_criteria = _line_starting("**Exit criteria:** tag anchored")
@@ -124,9 +99,7 @@ def test_tag_resolution_is_exact_and_untagged_route_is_gone():
     # The tag is matched by exact name, locally and on origin; a missing tag stops the run.
     text = _SKILL.read_text(encoding="utf-8")
     for required in (
-        "git check-ref-format refs/tags/<version>",
-        "git tag --list -- <version>",
-        "git ls-remote --tags origin refs/tags/<version>",
+        'scripts/resolve.py" tag <version>',
         "tag exists only locally",
         "origin could not be reached",
         "No tag `<version>` found locally or on origin",
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index bc690ebf7..c23760da0 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -5,8 +5,11 @@ and test_post_release_manifest.py; this file pins the decisions the text hands t
 1386). It pins words a reader acts on, never a length.
 """
 
+import re
 from pathlib import Path
 
+import pytest
+
 _SKILL_DIR = (
     Path(__file__).resolve().parents[2]
     / "src"
@@ -61,3 +64,178 @@ def test_additive_ref_still_names_the_old_guide_keys_for_schema_one():
     # The one line the no-guides sweep allows to name D_user_e2e_guides; it now keys off schema 1.
     (line,) = [ln for ln in _additive().splitlines() if "D_user_e2e_guides" in ln]
     assert "`schema_version` 1" in line
+
+
+# --- SKILL.md: the waves hand the git decisions to scripts/resolve.py (findings M1, M4, M8) ------
+
+
+def _skill() -> str:
+    return _SKILL.read_text(encoding="utf-8")
+
+
+def _wave(number: int) -> str:
+    """The text of `## Wave <number>:` up to the next level-two heading."""
+    text = _skill()
+    start = text.index(f"\n## Wave {number}:")
+    end = text.find("\n## ", start + 1)
+    return text[start : end if end != -1 else len(text)]
+
+
+def _call(subcommand: str) -> str:
+    return f'scripts/resolve.py" {subcommand}'
+
+
+@pytest.mark.parametrize(
+    "subcommand",
+    ["tag <version>", "lineage <version>", "baseline <version>", "stub <version> --dir"]
+    + ["finish <version> --dir"],
+)
+def test_skill_names_every_helper_subcommand_with_its_call(subcommand):
+    assert _call(subcommand) in _skill()
+    assert "uv run --no-project python " in _skill()
+
+
+def test_the_helper_is_called_in_the_wave_that_needs_it():
+    assert _call("tag <version>") in _wave(0)
+    assert _call("baseline <version> --output") in _wave(0)
+    assert _call("lineage <version>") in _wave(1)
+    assert _call("baseline <version>") in _wave(1) and "--default-branch" in _wave(1)
+    # Stub-first: the stub is made when the RUN header is written, at the end of Wave 2.
+    assert _call("stub <version> --dir") in _wave(2)
+    # Finish is the last write of the run.
+    assert _call("finish <version> --dir") in _wave(5)
+    assert _call("finish <version> --dir") not in _wave(2)
+
+
+@pytest.mark.parametrize(
+    "word",
+    [
+        "TAG_OK",
+        "TAG_ORIGIN_ONLY",
+        "TAG_LOCAL_UNVERIFIED",
+        "TAG_MISSING",
+        "TAG_LOCAL_ONLY",
+        "TAG_UNREACHABLE",
+        "TAG_DIFFERS",
+        "TAG_BAD_NAME",
+    ],
+)
+def test_wave_zero_says_what_each_tag_word_causes(word):
+    assert f"`{word}`" in _wave(0)
+
+
+@pytest.mark.parametrize("word", ["PASSED", "FAILED", "UNVERIFIED"])
+def test_wave_one_says_what_each_lineage_word_causes(word):
+    assert f"`{word}`" in _wave(1)
+
+
+def test_helper_rule_a_result_word_is_authoritative():
+    text = _skill()
+    assert "result word" in text and "is authoritative" in text
+    assert "never re-derives by hand" in text
+    assert "`<skill base>`" in text
+
+
+def test_a_differing_tag_stops_before_any_scan_or_write_and_never_moves_the_tag():
+    (row,) = [ln for ln in _wave(0).splitlines() if "`TAG_DIFFERS`" in ln]
+    assert "before any scan or write" in row
+    assert "`local_commit`" in row and "`origin_commit`" in row
+    assert "never retarget, move or delete the tag" in row
+
+
+def test_a_missing_tag_lists_similar_names_and_never_picks_one():
+    (row,) = [ln for ln in _wave(0).splitlines() if "`TAG_MISSING`" in ln]
+    assert "No tag `<version>` found locally or on origin" in row
+    assert "`similar`" in row and "never pick one" in row
+
+
+def test_wave_zero_keeps_the_stop_sentences_the_run_prints():
+    text = _wave(0)
+    for required in (
+        "tag exists only locally",
+        "tag not found locally and origin could not be reached",
+        "then continue, anchored to the tag",
+    ):
+        assert required in text, required
+    assert "`TAG_LOCAL_UNVERIFIED`" in text and "unverified" in text
+
+
+def test_a_stop_before_the_audit_log_is_open_writes_nothing_and_is_stated_in_chat():
+    text = _wave(0)
+    assert "Before `audit.log` is open" in text
+    assert "writes nothing" in text and "in chat only" in text
+
+
+def test_a_missing_helper_stops_the_run_instead_of_deciding_by_hand():
+    text = _wave(0)
+    assert "`uv` is not installed" in text and "`scripts/resolve.py` is missing" in text
+
+
+def test_wave_one_is_a_list_of_separate_steps_each_found_by_its_own_words():
+    wave = _wave(1)
+    steps = [
+        "1. **Anchor the scan to the tagged commit.**",
+        "2. **Check the lineage.**",
+        "3. **The tag must be local after the fetch.**",
+        "4. **Check the version metadata.**",
+    ]
+    positions = [wave.index(step) for step in steps]
+    assert positions == sorted(positions)
+    # Each step is its own line, so the old single paragraph cannot still be there.
+    lines = wave.splitlines()
+    assert all(any(ln.startswith(step) for ln in lines) for step in steps)
+    assert (
+        "git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags"
+        not in _skill()
+    )
+
+
+def test_wave_one_anchors_to_the_tag_and_removes_a_temporary_checkout():
+    wave = _wave(1)
+    for required in (
+        "git show <tag>:<path>",
+        "git ls-tree <tag>",
+        "git worktree remove",
+    ):
+        assert required in wave, required
+
+
+def test_lineage_step_reads_the_default_branch_live_and_never_reports_unverified_as_passed():
+    wave = _wave(1)
+    assert "git ls-remote --symref origin HEAD" in wave
+    assert "git symbolic-ref refs/remotes/origin/HEAD" in wave and "stale" in wave
+    assert "never as passed" in wave or "never report" in wave
+    for key in (
+        "`default_branch=`",
+        "`source=`",
+        "`reason=`",
+        "`contains=`",
+        "`tag-not-local`",
+    ):
+        assert key in wave, key
+    assert "may not yet have been merged back" in wave
+    assert "no remote branch contains `<tag>`" in wave
+
+
+def test_the_tag_must_be_local_after_the_fetch_or_the_run_stops():
+    (line,) = [
+        ln
+        for ln in _wave(1).splitlines()
+        if ln.startswith("3. **The tag must be local after the fetch.**")
+    ]
+    assert "STOP" in line
+
+
+def test_waves_zero_and_one_name_no_branch():
+    # The word "mainline" is allowed; a literal branch name is not.
+    for number in (0, 1):
+        assert re.search(r"\b(main|master|integration)\b", _wave(number)) is None, (
+            number
+        )
+
+
+def test_mode_detection_calls_baseline_and_says_how_far_behind_the_checkout_is():
+    wave = _wave(1)
+    for required in ("`behind`", "`--also`", "`skipped_incomplete`", "genuine doubt"):
+        assert required in wave, required
+    assert ".dev/releases/**" in wave and "docs/testing/**" in wave
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index f359e4a4a..17b7fb821 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3215,6 +3215,10 @@ _RELEASE_PREP_REASON = (
     "/sc:release-prep is on the never-as-worker list; its stage and commit lines run only "
     "in a person's own session, after the check, and it never pushes or merges"
 )
+_POST_RELEASE_REASON = (
+    "/sc:post-release is on the never-as-worker list; its temporary checkout of the tag and its "
+    "other git writes run only in a person's own session, where a person confirms each outward step"
+)
 _RELEASE_WRITE_REASON = (
     "/sc:release is on the never-as-worker list; this merge, tag, push or temporary checkout "
     "runs only in the person's own session, after the owner's go"
@@ -3749,10 +3753,10 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-post-release-protocol/SKILL.md",
         "git worktree add+git worktree remove",
-        "**Anchor the scan to the tagged commit.** Once the tag is resolved, read the release's code surface **at that tag** — e.g. `git show <tag>:<path>`, `git ls-tree <tag>`, or a `git worktree add` / `git archive` checkout of the tag — rather than the current working tree. Such a checkout is made in a temporary directory and removed with `git worktree remove` after the scan. Confirm the tag actually belongs to the release lineage. Resolve the default branch `<default-branch>` live with `git ls-remote --symref origin HEAD` (the `ref: refs/heads/<name>` line gives `<name>`); only when that call cannot reach the remote, fall back to `git symbolic-ref refs/remotes/origin/HEAD`, which can be stale. Record the value and which source gave it. Then run `git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags` (an explicit mapping, because `remote.origin.fetch` can leave that branch out and its tracking ref stale or absent) and `git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>`; never compare against a bare local branch name, which can be far behind its remote. If the fetch fails or the value came from the fallback, report the ancestry check as **unverified**, never as passed. If the tag is **not** an ancestor of the mainline, or the tree's version metadata disagrees with the tag, treat that as a release-integrity finding and report it before proceeding; with the finding, first refresh every remote branch ref with `git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'` (the earlier fetch got only the default branch; this explicit mapping does not depend on `remote.origin.fetch`, which a single-branch clone narrows, and `--prune` drops the tracking refs of branches deleted on the remote; it has no `--tags` because with `--prune` that would also delete local tags the remote lacks; if this one fails, say the list may be incomplete), then list the remote branches that contain the tag (`git branch -r --contains <tag>`, without the `origin/HEAD ->` alias line, at most 10, say when the list is cut off; when none: \"no remote branch contains `<tag>`\") and say that the release branch may not yet have been merged back into the default branch and should be merged back by pull request. Never hard-code a branch name.",
+        "1. **Anchor the scan to the tagged commit.** Read the release's code surface **at the tag**, never in the current working tree, which can be ahead of or behind the release: `git show <tag>:<path>`, `git ls-tree <tag>`, or a checkout of the tag in a temporary directory (`git worktree add`, or `git archive`). Remove such a checkout with `git worktree remove` after the scan.",
     ): (
-        "deferred:P4",
-        "/sc:post-release is converted in P4 with every outward and git-writing step off under --unattended (decision D4)",
+        "never-worker",
+        _POST_RELEASE_REASON,
     ),
     (
         "src/superclaude/skills/sc-post-release-protocol/SKILL.md",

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
