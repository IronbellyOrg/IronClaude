50f3d11e7e309714fd0e0521db96c67601811eb4
Review one task for spec compliance.

Task brief: 
## Task 3: Rebuild the dataset and report the new coverage counts

Depends on: Task 2

The command `uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts` was run once on 3 Dec 2026 and is refused with `RebuildError`: the first snapshot's manifest records the hash `1ae0fc77fb53` for `survey-local.json` and the file on disk hashes to `118de318d600`. That refusal is already recorded in `.dev/estimation/evidence/dataset-rebuild-20261203.md` and stays there unchanged; the first snapshot, its manifests and `survey-local.json` are never edited. The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same raw pages is allowed. Write `./artifacts/fresh-build.py` (a short script, run with `uv run python -I` from the repository root) that does what `rebuild.rebuild` does (`rebuild.py:97-175`) minus its comparison of input hashes: it reads `survey.json`, `survey-local.json` and the raw folders from `.dev/estimation/dataset/4af79006e845/` and `.dev/estimation/local/4af79006e845/` in place; scans `~/.claude/projects/` with `transcripts.scan_and_write(root, projects, repos)` (`repos` from `survey.scope_of`, as `rebuild.py:126-130`); calls `build_dataset.run` with `postprocess=rebuild.make_postprocess(registry, public_in, local_in)`, the pending non-public `transcript-intervals.jsonl` as `interval_path`, `registry_path` of `.dev/estimation/subsystems.json` and `input_snapshot="4af79006e845"`; then calls `build_dataset.finalize(root)` and `table.run` on the new snapshot folder; and on any exception removes both pending folders (`visibility.pending_root`) and re-raises. (The `build-dataset` command of the CLI calls the same `build_dataset.run` without the registry hook, so its snapshot would carry no `subsystems` and `estimate build-table` would refuse it.) Run the script once. The first snapshot is `.dev/estimation/dataset/4af79006e845/` (with `.dev/estimation/local/4af79006e845/`); it is never written to. `~/.claude/projects/` holds about 390 main session logs and subagent logs below them; every one is read. If the script raises, stop, add its error text to `.dev/estimation/evidence/dataset-rebuild-20261203.md` below the existing record, and do not work around it. Append to `.dev/estimation/evidence/dataset-rebuild-20261203.md` (below the existing refusal record, which stays as it is) a section `## Fresh build` with: the text of `./artifacts/fresh-build.py`; the new snapshot id; the count of records whose `active_coverage` is `complete`, `partial` and `unavailable` for the public records alone (the old counts of `4ee616f7a807` are 7, 16 and 32 of its 55 public records), for the non-public records as three bare counts with no repository named, and for all records together (the old manifest holds 62: 55 public and 7 non-public); the transcript coverage figures of `transcript-coverage.json` (file counts and the oldest timestamp, no path of a non-public repository); and any rebuild message that refused or skipped something. Copy no figure by hand: generate the counts with a short `uv run python -I` call over `dataset.jsonl` of the new snapshot and paste its output.

Acceptance criteria:
- T3.AC1: A new folder `.dev/estimation/dataset/<new id>/` holds `dataset.jsonl`, `manifest.json`, `table.json` and `table-report.md`, and its `manifest.json` carries a `policy_sha256` equal to the first token of the last line of `.dev/estimation/policy-hash.txt` and a non-null `registry_sha256`.
- T3.AC2: `.dev/estimation/evidence/dataset-rebuild-20261203.md` still begins with its refusal record (the heading `# Dataset rebuild of 3 Dec 2026: refused`) and states the three coverage counts for public, non-public and all records, and the three counts of each side add up to the `included` count of that side in the new manifest (and the two sides to the manifest's total `included`).
- T3.AC3: `git status --short` shows nothing under `.dev/estimation/local/` and `git check-ignore -v .dev/estimation/local/<new id>` names `.dev/estimation/.gitignore`; `uv run pytest tests/estimate/test_committed_privacy.py -q` passes.
- T3.AC4: Nothing else in the repository changed except the new snapshot folder, the evidence file and the Task 1 and Task 2 files.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: 50f3d11e7e309714fd0e0521db96c67601811eb4
Diff against the start snapshot: 
diff --git a/.dev/estimation/evidence/dataset-rebuild-20261203.md b/.dev/estimation/evidence/dataset-rebuild-20261203.md
deleted file mode 100644
index b7ecca107..000000000
--- a/.dev/estimation/evidence/dataset-rebuild-20261203.md
+++ /dev/null
@@ -1,39 +0,0 @@
-# Dataset rebuild of 3 Dec 2026: refused
-
-Status: the rebuild was refused. No new snapshot exists. Nothing was worked around.
-
-## Command
-
-`uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts` (run from the repository root, 3 Dec 2026, about 20:49 UTC).
-
-## Refusal text (verbatim)
-
-```
-superclaude.cli.estimate.rebuild.RebuildError: the inputs read for the rebuild differ from the hashes of the first snapshot
-```
-
-The refusal is `rebuild.py:163-166`. The half-written pending folders were removed by the code (`rebuild.py:167-172`); `.dev/estimation/dataset/` still holds only `4af79006e845` and `4ee616f7a807`, and `git status --short .dev/estimation` shows only the two Task 1 policy files.
-
-## Which input differs
-
-A read-only diagnostic (a copy of the same call with a wrapper that prints each hash; script `/tmp/ironclaude-impl/diag_rebuild.py`, not kept in the repository) compared the hashes of the rebuild's inputs with `source_hashes` of `.dev/estimation/dataset/4af79006e845/manifest.json`:
-
-| Input | First snapshot | This run |
-|---|---|---|
-| `survey.json` | `748f2ce2aff4` | same |
-| `raw/IronbellyOrg/IronClaude` | `966c00563dff` | same |
-| `issue-summaries/IronbellyOrg/IronClaude` | `7df0f3cafc4a` | same (all 8 summary files hash as recorded) |
-| `survey-local.json` (in `.dev/estimation/local/4af79006e845/`, git-ignored) | `1ae0fc77fb53` | `118de318d600` **differs** |
-| `transcript_interval_sha256` | `46db00f5b1d7` | `88fdfae1f47d` (expected: a rescan is meant to change it; not the cause) |
-
-The raw hashes of the non-public folders in `manifest-local.json` were not the cause: the refusal needs only the one differing file above.
-
-## Probable cause (not proven)
-
-`survey-local.json` was last written on 2026-12-01 08:32:38 UTC, in the same second as the committed `survey.json` and the manifests. Commit `6e3cad939` (1 Dec 2026, "remove non-public repositories from every committed file (issue 721)") moved the named non-public rows out of the committed survey into this local file and rewrote the manifests. The committed manifest of `4af79006e845` still records the hash `1ae0fc77fb53` for the local file, the file on disk now hashes to `118de318d600`, so the manifest and the file disagree. The old content of the local file is not stored anywhere, so the difference cannot be inspected.
-
-## What was not done
-
-- The first snapshot, its manifests and `survey-local.json` were not touched.
-- No coverage counts exist: the counts asked for (complete, partial, unavailable for public, non-public and all records) need the new `dataset.jsonl`, which was never written. The old counts stay those of `4ee616f7a807`: 7, 16 and 32 of its 55 public records.
-- `transcript-coverage.json` of a new run does not exist either.
diff --git a/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py
new file mode 100644
index 000000000..e194633ec
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py
@@ -0,0 +1,54 @@
+"""Fresh dataset build over the raw pages of the first snapshot and a new scan of the session logs.
+
+Does what ``rebuild.rebuild`` does (rebuild.py:97-175) minus its comparison of the input hashes with the first snapshot.
+Run from the repository root: ``uv run python -I <this file>``. Nothing in the first snapshot is written to.
+"""
+
+import json
+import shutil
+from pathlib import Path
+
+from superclaude.cli.estimate import (
+    build_dataset,
+    classify_paths,
+    rebuild,
+    survey,
+    table,
+    transcripts,
+    visibility,
+)
+
+FIRST = "4af79006e845"
+root = visibility.ROOT
+public_in, local_in = root / "dataset" / FIRST, root / "local" / FIRST
+for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+    if visibility.pending_root(side, root).exists():
+        raise SystemExit(f"{visibility.pending_root(side, root)} exists; not overwriting")
+registry_path = root / "subsystems.json"
+registry = classify_paths.load_registry(registry_path)
+try:
+    repos, _ = survey.scope_of(
+        json.loads((public_in / "survey.json").read_text(encoding="utf-8")),
+        local_in / "survey-local.json",
+    )
+    transcripts.scan_and_write(root, transcripts.PROJECTS, repos)
+    interval = (
+        visibility.pending_root(visibility.NON_PUBLIC, root)
+        / "transcript-intervals.jsonl"
+    )
+    manifest = build_dataset.run(
+        root,
+        public_in=public_in,
+        local_in=local_in,
+        postprocess=rebuild.make_postprocess(registry, public_in, local_in),
+        interval_path=interval,
+        registry_path=registry_path,
+        input_snapshot=FIRST,
+    )
+except BaseException:  # nothing is published: remove the half-written pending folders
+    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+        shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
+    raise
+sid = build_dataset.finalize(root)
+table.run(root / "dataset" / sid)
+print(f"new snapshot {sid}; included {manifest['included']}, excluded {manifest['excluded']}")

diff --git a/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py
new file mode 100644
index 000000000..e194633ec
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py
@@ -0,0 +1,54 @@
+"""Fresh dataset build over the raw pages of the first snapshot and a new scan of the session logs.
+
+Does what ``rebuild.rebuild`` does (rebuild.py:97-175) minus its comparison of the input hashes with the first snapshot.
+Run from the repository root: ``uv run python -I <this file>``. Nothing in the first snapshot is written to.
+"""
+
+import json
+import shutil
+from pathlib import Path
+
+from superclaude.cli.estimate import (
+    build_dataset,
+    classify_paths,
+    rebuild,
+    survey,
+    table,
+    transcripts,
+    visibility,
+)
+
+FIRST = "4af79006e845"
+root = visibility.ROOT
+public_in, local_in = root / "dataset" / FIRST, root / "local" / FIRST
+for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+    if visibility.pending_root(side, root).exists():
+        raise SystemExit(f"{visibility.pending_root(side, root)} exists; not overwriting")
+registry_path = root / "subsystems.json"
+registry = classify_paths.load_registry(registry_path)
+try:
+    repos, _ = survey.scope_of(
+        json.loads((public_in / "survey.json").read_text(encoding="utf-8")),
+        local_in / "survey-local.json",
+    )
+    transcripts.scan_and_write(root, transcripts.PROJECTS, repos)
+    interval = (
+        visibility.pending_root(visibility.NON_PUBLIC, root)
+        / "transcript-intervals.jsonl"
+    )
+    manifest = build_dataset.run(
+        root,
+        public_in=public_in,
+        local_in=local_in,
+        postprocess=rebuild.make_postprocess(registry, public_in, local_in),
+        interval_path=interval,
+        registry_path=registry_path,
+        input_snapshot=FIRST,
+    )
+except BaseException:  # nothing is published: remove the half-written pending folders
+    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+        shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
+    raise
+sid = build_dataset.finalize(root)
+table.run(root / "dataset" / sid)
+print(f"new snapshot {sid}; included {manifest['included']}, excluded {manifest['excluded']}")

diff --git a/.dev/estimation/dataset/941292874988/manifest.json b/.dev/estimation/dataset/941292874988/manifest.json
new file mode 100644
index 000000000..b9295c69e
--- /dev/null
+++ b/.dev/estimation/dataset/941292874988/manifest.json
@@ -0,0 +1,69 @@
+{
+  "excluded": 229,
+  "extractor_version": "build_dataset-1/records-1",
+  "gap_rule": "min(gap, T)",
+  "idle_thresholds_seconds": [
+    300,
+    900,
+    1800
+  ],
+  "included": 62,
+  "input_snapshot": "4af79006e845",
+  "policy_line": "63aa3d1ed379cd14cac52433938965fbbcd5fbd5934335c8e86f3556849cf8b5 O-9 not applicable, owner decision 3 Dec 2026",
+  "policy_sha256": "63aa3d1ed379cd14cac52433938965fbbcd5fbd5934335c8e86f3556849cf8b5",
+  "queries": {
+    "IronbellyOrg/IronClaude": {
+      "claim_edits": [
+        "gh api graphql -f query=query { repository(owner: \"IronbellyOrg\", name: \"IronClaude\") { nameWithOwner } node(id: \"<id>\") { ... on IssueComment { databaseId userContentEdits(first: 100) { nodes { createdAt editedAt deletedAt diff } pageInfo { hasNextPage endCursor } } } } }"
+      ],
+      "comments": [
+        "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>"
+      ],
+      "issues": [
+        "gh api repos/<repo>/issues --method GET -f per_page=100 -f page=<p> -f state=closed"
+      ],
+      "pull_commits": [
+        "gh api repos/<repo>/pulls/<n>/commits --method GET -f per_page=100 -f page=<p>"
+      ],
+      "pull_detail": [
+        "gh api repos/<repo>/pulls/<n> --method GET"
+      ],
+      "pull_files": [
+        "gh api repos/<repo>/pulls/<n>/files --method GET -f per_page=100 -f page=<p>"
+      ],
+      "pulls": [
+        "gh api repos/<repo>/pulls --method GET -f per_page=100 -f page=<p> -f state=closed"
+      ],
+      "timeline": [
+        "gh api repos/<repo>/issues/<n>/timeline --method GET -f per_page=100 -f page=<p>"
+      ]
+    }
+  },
+  "raw_data_captured": "2026-11-30",
+  "registry_sha256": "51e25c5a2e2c767aee7deaaaf5794ae3167c9ac2170aa5a0c900e71b9e1dcabf",
+  "repositories": [
+    {
+      "claimed_acquired_not_listed": 0,
+      "excluded": 143,
+      "included": 55,
+      "repository": "IronbellyOrg/IronClaude",
+      "visibility": "public"
+    },
+    {
+      "claimed_acquired_not_listed": 0,
+      "excluded": 86,
+      "included": 7,
+      "repository": "(non-public repositories, aggregate)",
+      "visibility": "non_public"
+    }
+  ],
+  "schema_version": "1",
+  "snapshot_id": "941292874988",
+  "source_hashes": {
+    "issue-summaries/IronbellyOrg/IronClaude": "7df0f3cafc4a3c31072b83fa32c62d4239ac75a068ae4e8ca09a64b2e0e5391c",
+    "raw/IronbellyOrg/IronClaude": "966c00563dff35efe5b03c57b96338dd13195c3b3b6a6b188dff783d58d65ab1",
+    "survey-local.json": "118de318d600b47c60856ac947d26f9876f61242c9f205566a360dfcf0e3b5df",
+    "survey.json": "748f2ce2aff4b8cec3e47e4bf83a19d27bdb92609815f14f8cf08298b68e80a2"
+  },
+  "transcript_interval_sha256": "dcbee143a3ed7a78cce413dbaedc3611ef7f8bece8650128aa8650b9ee77a836"
+}


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b: not run for this task (no source symbol changed).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/evidence/dataset-rebuild-20261203.md b/.dev/estimation/evidence/dataset-rebuild-20261203.md
index b4df90c8c..1ed5532be 100644
--- a/.dev/estimation/evidence/dataset-rebuild-20261203.md
+++ b/.dev/estimation/evidence/dataset-rebuild-20261203.md
@@ -46,7 +46,7 @@ The `build-dataset` command of the CLI calls the same `build_dataset.run` but pa
 
 Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.
 
-New snapshot: `941292874988` (`.dev/estimation/dataset/941292874988/`, with `.dev/estimation/local/941292874988/`, git-ignored). Its manifest names `4af79006e845` as `input_snapshot` because the raw pages are read from there (the plan does not require this).
+New snapshot: `941292874988` (`.dev/estimation/dataset/941292874988/`, with `.dev/estimation/local/941292874988/`, git-ignored). Its manifest names `4af79006e845` as `input_snapshot` because the raw pages are read from there (the script passes `input_snapshot="4af79006e845"`, as the plan text prescribes; no acceptance check depends on it).
 
 ### Script text
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/estimation/evidence/dataset-rebuild-20261203.md:49 anchor=.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/TASK-WF-finishIssue721Th-20261203-205450.md:57 chk=n,y,n,n family=T3-evidence-false-claim fix=delete the parenthetical "(the plan does not require this)" from line 49 first=A1 origin=new: The evidence file says the plan does not require the manifest to name 4af79006e845 as input_snapshot. That is false: Task 3 tells the script to call build_dataset.run with input_snapshot="4af79006e845". No figure is affected.
Saved-probe re-check hit locations (may be empty): 49:New snapshot: `941292874988` (`.dev/estimation/dataset/941292874988/`, with `.dev/estimation/local/941292874988/`, gi
99:        input_snapshot=FIRST,
115:snapshot 941292874988 input_snapshot 4af79006e845
(command: grep -n -i -E "plan does not require|input_snapshot" .dev/estimation/evidence/dataset-rebuild-20261203.md)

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
