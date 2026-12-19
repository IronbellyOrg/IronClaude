de111c60a1181f609ccb05b8318098990f17b101
Review one task for spec compliance.

Task brief: ## Task 1: Freeze the 50-log selection and the miss definition

Write a read-only script `.dev/issues/1298/coverage/select.py` (working file, run with `uv run --no-project python -I`) that picks the 50 most recently modified `*.jsonl` files larger than 1,000,000 bytes directly under `~/.claude/projects/*/` (2,385 files qualified on 2026-12-17, so the proof is not blocked) and writes `.dev/issues/1298/coverage/selection.tsv` with one row per log: path, size in bytes at freeze, frozen byte boundary (that size cut back to the last newline), SHA-256 of the bytes up to the boundary only. The same file records the byte rule and the number of eligible files at freeze time. If fewer than 50 qualify the script stops and reports the proof as blocked; it never falls back to a smaller sample. The script opens logs read-only and writes only under `.dev/issues/1298/coverage/`.

Also write `.dev/issues/1298/coverage/miss-definition.md` before any reader starts. It states what counts as an ask: an assistant message or tool call after which the session waits for a person's answer, decision, approval or choice (the next human record answers it, or the session ends without moving on). A miss is any of: an ask the readers labelled that the sweep does not report; a dropped option or required field; an incorrect merge; an invented ask; an incorrectly settled ask; incomplete coverage reported as complete. A multi-question `AskUserQuestion` whose questions and options all reach the relay is recorded as "grouping lost", not as a miss. Every ask is tagged by form (marker, selection, dispatch, announced file ask, unannounced `Write`, unannounced `Edit`, Bash or script, legacy file key, unmarked chat, other) and by the route that captured it. A file-borne ask counts as detected when the sweep relays an ask for that decision by any route. A historic legacy file question is labelled open or answered from human-answer evidence in the log, never from its own `status` line. An observed form left undetected is a failed criterion; there is no exemption list. Design section 3.7 step 1 and section 4 decision 7 give the source of these rules.

Acceptance criteria:
- `selection.tsv` has exactly 50 data rows, every size is above 1,000,000 bytes, every row has a boundary that ends at a newline and a 64-hex SHA-256 of the bytes up to it, and the header records the byte rule and the eligible count.
- `miss-definition.md` exists and its file time is earlier than every batch file written by Task 2 and Task 3.
- Recomputing the SHA-256 of the first boundary bytes of every log from the recorded `selection.tsv` reproduces the same prefix hashes even when a log has grown since, and a check of the script source shows that it opens logs read-only and writes only under `.dev/issues/1298/coverage/`.

AC ids (source order):
T1.AC1: `selection.tsv` has exactly 50 data rows, every size is above 1,000,000 bytes, every row has a boundary that ends at a newline and a 64-hex SHA-256 of the bytes up to it, and the header records the byte rule and the eligible count.
T1.AC2: `miss-definition.md` exists and its file time is earlier than every batch file written by Task 2 and Task 3.
T1.AC3: Recomputing the SHA-256 of the first boundary bytes of every log from the recorded `selection.tsv` reproduces the same prefix hashes even when a log has grown since, and a check of the script source shows that it opens logs read-only and writes only under `.dev/issues/1298/coverage/`.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: de111c60a1181f609ccb05b8318098990f17b101
Diff against the start snapshot: diff --git a/.dev/issues/1298/coverage/miss-definition.md b/.dev/issues/1298/coverage/miss-definition.md
new file mode 100644
index 000000000..8a916ce9e
--- /dev/null
+++ b/.dev/issues/1298/coverage/miss-definition.md
@@ -0,0 +1,52 @@
+# Slice 0: what counts as an ask, a miss, a form and a route
+
+Written before any reader starts (plan Task 1; design section 3.7 step 1 and section 4 decision 7). Working file: never staged, never committed.
+
+## What counts as an ask
+
+An assistant message or tool call after which the session waits for a person's answer, decision, approval or choice. The wait ends when the next human record answers it, or when the session ends without moving on. "As of the boundary": a log is read only up to its frozen byte boundary in `selection.tsv`; an ask with no answer inside that boundary is open as of the boundary.
+
+A historic legacy file question is labelled open or answered from human-answer evidence in the log (the human record that follows), never from the `status` line of the file it names.
+
+## What counts as a miss
+
+A miss is any of:
+
+- an ask the readers labelled that the sweep does not report;
+- a dropped option or required field (the ask is reported but loses an option, the category or the evidence);
+- an incorrect merge (two asks reported as one, or one ask reported as two without a repair link);
+- an invented ask (the sweep reports an ask the readers did not label);
+- an incorrectly settled ask (reported as answered when the log shows it open, or open when answered);
+- incomplete coverage reported as complete.
+
+A multi-question `AskUserQuestion` whose questions and options all reach the relay is recorded as "grouping lost", not as a miss.
+
+## Form tags (one per ask)
+
+- `marker`: a line that starts `DECISION NEEDED:` in assistant text;
+- `selection`: an `AskUserQuestion` tool use;
+- `dispatch`: a Bash `orchestration ask` call (or script that sends one);
+- `announced-file-ask`: a file written or edited that holds an ask, announced by the same text in a chat message that names the file;
+- `unannounced-write`: a `Write` that holds an ask and has no such announcement;
+- `unannounced-edit`: an `Edit` that holds an ask and has no such announcement;
+- `bash-or-script`: any other ask sent through a Bash command or a script;
+- `legacy-file-key`: a file whose frontmatter holds `needs_human_decision: true` with a `## Question` section;
+- `unmarked-chat`: a question or decision request in chat text with no marker line;
+- `other`: anything else, with a one-line description.
+
+## Route tags (one per ask: how the sweep, as it stands on the unedited tree, or the new design captures it)
+
+- `sweep-marker`, `sweep-selection`, `sweep-dispatch`: the three existing detectors;
+- `sweep-file-write`, `sweep-file-edit`: the new `Write`/`Edit` route (Task 18);
+- `scan-only`: the bounded changed-file scan (FR-040);
+- `hook-heuristic`: only the unmarked-ask heuristic of the hook (it logs, never relays);
+- `none`: captured by no route.
+
+A file-borne ask counts as detected when the sweep relays an ask for that decision by any route.
+
+## Rules for the review
+
+- An observed form left undetected is a failed criterion. There is no exemption list.
+- Numbers are reported per form and per route. Recall and false positives are never merged into one score.
+- Readers copy no secret, token or credential into any file. Labels hold form names, counts and short quotes only, each citing the record uuid of the ask (a record inside the frozen boundary).
+- Disagreements between the two readers of a batch are settled from the log text inside the boundary, and the settlement is recorded.
diff --git a/.dev/issues/1298/coverage/select.py b/.dev/issues/1298/coverage/select.py
new file mode 100644
index 000000000..a6322273c
--- /dev/null
+++ b/.dev/issues/1298/coverage/select.py
@@ -0,0 +1,124 @@
+"""Slice 0, step 1: freeze the 50 most recently modified large session logs.
+
+Read-only on the logs: every log is opened with mode 'rb' and nothing is written under the log folder.
+Only .dev/issues/1298/coverage/selection.tsv is written, and only once (a frozen selection is never replaced).
+
+Run:  uv run --no-project python -I .dev/issues/1298/coverage/select.py          # freeze
+      uv run --no-project python -I .dev/issues/1298/coverage/select.py --verify # recompute the prefix hashes
+
+Each row records: path, size at freeze, frozen byte boundary (the size cut back to the last newline) and the SHA-256 of
+the bytes up to the boundary only. A log that grows after the freeze keeps its prefix hash, so the proof does not depend
+on the log standing still.
+"""
+import hashlib
+import sys
+import time
+from pathlib import Path
+
+MIN_BYTES = 1_000_000
+WANT = 50
+HERE = Path(__file__).resolve().parent
+OUT = HERE / "selection.tsv"
+LOGS = Path.home() / ".claude" / "projects"
+RULE = "the 50 most recently modified *.jsonl files larger than 1,000,000 bytes directly under ~/.claude/projects/*/"
+
+
+def boundary_of(fh, size):
+    """Largest b such that b <= size and the byte before b is a newline (0 when none)."""
+    pos = size
+    chunk = 65536
+    while pos > 0:
+        start = max(0, pos - chunk)
+        fh.seek(start)
+        data = fh.read(pos - start)
+        i = data.rfind(b"\n")
+        if i >= 0:
+            return start + i + 1
+        pos = start
+    return 0
+
+
+def prefix_hash(path, boundary):
+    h = hashlib.sha256()
+    left = boundary
+    with open(path, "rb") as fh:
+        while left > 0:
+            blk = fh.read(min(1 << 20, left))
+            if not blk:
+                break
+            h.update(blk)
+            left -= len(blk)
+    return h.hexdigest(), boundary - left
+
+
+def freeze():
+    if OUT.exists():
+        print("selection.tsv already exists: a frozen selection is never replaced", file=sys.stderr)
+        return 3
+    found = []
+    for d in sorted(LOGS.iterdir()):
+        if not d.is_dir():
+            continue
+        for p in d.glob("*.jsonl"):
+            try:
+                st = p.stat()
+            except OSError:
+                continue
+            if st.st_size > MIN_BYTES:
+                found.append((st.st_mtime, str(p)))
+    eligible = len(found)
+    if eligible < WANT:
+        print(f"proof blocked: only {eligible} eligible logs, need {WANT}; no smaller sample is used", file=sys.stderr)
+        return 2
+    found.sort(key=lambda t: (-t[0], t[1]))
+    rows = []
+    for _, p in found[:WANT]:
+        with open(p, "rb") as fh:
+            fh.seek(0, 2)
+            size = fh.tell()
+            b = boundary_of(fh, size)
+        digest, got = prefix_hash(p, b)
+        if got != b:
+            print(f"short read for {p}: {got} of {b}", file=sys.stderr)
+            return 4
+        rows.append((p, size, b, digest))
+    HERE.mkdir(parents=True, exist_ok=True)
+    with open(OUT, "w", encoding="utf-8") as w:
+        w.write(f"# byte rule: {RULE}\n")
+        w.write(f"# eligible files at freeze: {eligible}\n")
+        w.write(f"# frozen at: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n")
+        w.write("# hash: SHA-256 of the bytes up to the boundary only; a log that grew past its boundary is not a change\n")
+        w.write("path\tsize_at_freeze\tboundary\tsha256_prefix\n")
+        for p, size, b, digest in rows:
+            w.write(f"{p}\t{size}\t{b}\t{digest}\n")
+    print(f"froze {len(rows)} logs of {eligible} eligible; wrote {OUT}")
+    return 0
+
+
+def read_rows():
+    rows = []
+    for line in OUT.read_text(encoding="utf-8").splitlines():
+        if not line or line.startswith("#") or line.startswith("path\t"):
+            continue
+        p, size, b, digest = line.split("\t")
+        rows.append((p, int(size), int(b), digest))
+    return rows
+
+
+def verify():
+    bad = 0
+    grown = 0
+    rows = read_rows()
+    for p, size, b, digest in rows:
+        cur, got = prefix_hash(p, b)
+        if got != b or cur != digest:
+            bad += 1
+            print(f"PREFIX CHANGED: {p}")
+        if Path(p).stat().st_size > size:
+            grown += 1
+    print(f"rows={len(rows)} prefix_changed={bad} grown_past_boundary={grown}")
+    return 1 if bad else 0
+
+
+if __name__ == "__main__":
+    sys.exit(verify() if "--verify" in sys.argv[1:] else freeze())
diff --git a/.dev/issues/1298/coverage/selection.tsv b/.dev/issues/1298/coverage/selection.tsv
new file mode 100644
index 000000000..3f1179bc0
--- /dev/null
+++ b/.dev/issues/1298/coverage/selection.tsv
@@ -0,0 +1,55 @@
+# byte rule: the 50 most recently modified *.jsonl files larger than 1,000,000 bytes directly under ~/.claude/projects/*/
+# eligible files at freeze: 2387
+# frozen at: 2026-12-17T23:21:03Z
+# hash: SHA-256 of the bytes up to the boundary only; a log that grew past its boundary is not a change
+path	size_at_freeze	boundary	sha256_prefix
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1298/e76cc9df-28ab-4849-bc88-4fdb4b131b0d.jsonl	17476484	17476484	48b9948624f3deb7618fb6227f6441b4397a94f45bb01219403d55f7119e0540
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronOrca-Coordinator/efaf106d-c2da-4bb2-b7aa-042bb09600fc.jsonl	59704706	59704706	2f3616ad2b0d1a3cb29a1d674d790e4d14f75ec6c240d2d9bfb12efabf7cee67
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/570d184f-2742-4af3-8d75-4efb9965ed88.jsonl	26469123	26469123	add5c5a2709851e642f11076a6a514797531b4eac9b7620b64ba23c6b8911d0f
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1443/65139869-d01f-4c4c-8a63-2b5b9046304b.jsonl	9516065	9516065	8e6910bb328d076b9ab72cc30343ecba61e65496407d341c42dd5c03d232572f
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/bdd4d86e-1821-400a-83ec-45a3033d0177.jsonl	1678725	1678725	3e530a54351bc463933244555a6f03843064a6b20fc34740848973bea05059d5
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-566/fa4e38ab-6195-47b5-84df-86dd49f58a72.jsonl	18132278	18132278	93d7fd2f0554698ec870a5347b5e4ef0870b68d82d9f48982b79799eb260e66b
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/d7093a51-0363-4e4a-a166-173e2e92e1e4.jsonl	2228471	2228471	c5f557913882db9b0067b9ab32598adde277faadfeba8f31eef40bd44f06f766
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/2471fb62-497b-40bb-8f15-efa296348b43.jsonl	67659614	67659614	b74da5750dbb2e184dd7fce36456dc031aeb8fd6d8aab915393e691cc9739b45
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917/dcbb2671-04ac-4f7a-9b6b-0bfbef9eef0d.jsonl	43862243	43862243	d5b23159dbbe8e4f52394f8a5b3e3a2afffef15767a8717be7c200c38fbe711b
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/ed9332dc-644a-4fde-bb6d-3a694a95eeef.jsonl	2295481	2295481	6c0ee2d33afdee0206821060894198622371e90e0f44158e1805f2c944d5f528
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-634/ebb63f7f-c9ac-4e0d-9cd7-36d03ec47c17.jsonl	19642806	19642806	755b6f7e9291328f161eaf49f697070c415581e9c22af013fd3329d68e2d250e
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/8dae938e-96fc-4fb9-aed2-b92a966e02d7.jsonl	22502833	22502833	6f7525db62a07202d941c8d83febe77b6d52dc5c0d1e8c087c18d98341a72c5b
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/9783c0ad-c902-4bb3-8c91-df5e8ccc2e04.jsonl	2203017	2203017	4de696708cb44aebdd6a3ee756ca2a77f7e0be1cb7f9715c145e5a7e42fa7896
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/e5b42ab1-49f9-4585-bf60-4bbf67be2771.jsonl	2231392	2231392	b740b52c30647ce5537b7315be31b2bd467b30e298d5489ebfdb14f9c47ba3aa
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Ironeye-Coordinator/b8da781e-59f0-468f-b550-e91df67dc508.jsonl	3521356	3521356	2e86b006a411b9e9078702685015e58fa41b7e91f6d469774ba8e59216894140
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/4d55cf4e-4e03-41db-8088-93006c786799.jsonl	19146710	19146710	dad62471775687537dccff26c4c1b139aad631963a1259f4a0274931488f3718
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/9e350bd5-5d23-488e-97d5-de665ed59fca.jsonl	4887136	4887136	b104895a90abf3ad12a8d3b76dcf1efd2bc471f9d9f8ce3d5f3ead79987485f1
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/c60c5d30-2db2-42ff-82dc-00032b1607cc.jsonl	1982005	1982005	0d2c01976dee19370ea7ae2dd91de8d9a678359612e84ac82c537791239bcb76
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/435808a8-596a-42be-9cc5-9ba10a586b31.jsonl	2015514	2015514	c3cf6d466f4c8b1e840ab092863586eab2ced73a33c19001fc194c7905c6e0f7
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/9f109593-3489-4218-87f0-183cfdace6f5.jsonl	1845916	1845916	c1f9941c5ea039b65b518619cc207deba0a0d462b260c0fd4062566df37c7f14
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917-trkc/b621ce27-379e-42b7-b4dc-44741296daa3.jsonl	6539326	6539326	cb2d6d96dcdb2445aec589591ff74debe0bfc560d1a46753eaf03d9c1ee44552
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917-trkb/2bea39e4-b27b-4a50-ad6c-77ae990d9101.jsonl	8145346	8145346	d95f789f3ec68c37c3424080cef9d7ce6c3310da0de2ec1620d5629af76fed78
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-569/f261ca19-5d64-44f2-bc31-2dfa199c38ae.jsonl	17731890	17731890	c4ce69c866723c06bd4b9fc6d3c3e104b31c3c82a61acbb07e92313edb435389
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-663/9a44fb71-e211-4248-854e-90c67978b7d3.jsonl	19864200	19864200	13090f78cb73424e1db9d8f7c553804251ccd6b90e40f0e5bc9831bc42d29674
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-598/ccee4980-3994-4e72-aefa-7275dd2a409a.jsonl	27475216	27475216	64951dbc2e9b5910fc3e3befa9c968384a7e8430e83607294af697352e90ba3a
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/c58e8c20-03ae-457f-a5b0-3292b9f6e2f6.jsonl	1929577	1929577	777b6e3427763788c28ea79da4322a48d42def62d5ad9ef959b3c65646dc6100
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1252/220d769e-2d0e-4737-afdb-f4b945011edd.jsonl	10641092	10641092	4f13fba49bdd510c26dff2d5ada5d1d36224cc444a899102a2d3dbec9e2aa704
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-900/f60d35d7-2918-491c-b7e0-b00921634cd1.jsonl	47118632	47118632	f874b5d93522f03f5a5919c4b2a2851faa623f961c602b35f4b081b90abc6674
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-820/8ce3cdc7-1260-4c2d-97fe-dbf6cd10398b.jsonl	16442185	16442185	5b12cb6b52ded99af62443b3e6ca1b4400408a76559ff109f1b85af17e375c85
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-757/4f153834-be57-4afa-aebc-456c11854b33.jsonl	14672357	14672357	5f934b15a2b298272e749da2b9692d0f585500c68546b8e9714b4d0d61816420
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1399/79452ada-e3f8-459b-83b5-b6f8cd1f87b7.jsonl	5172162	5172162	63a63ba7ba2b3e8c90a40acac39b123f8af07473f61a1b3782aadcefb9c70b4c
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1399/d5523d2d-9394-4413-8ea6-abd465e148a4.jsonl	64427446	64427446	aeec6f8cd2b55a44ca336d60453aff4eade0eab1c96c520c8553eda02f2a7e3f
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1347/d6e98924-e736-4666-80bb-cb7e3f64603c.jsonl	54209674	54209674	417b5900d22cb58f0eff269007801c625d2409c148064676d0c91dee3c43b0fb
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1062/056297d4-653a-4c2a-8f75-0597edaf05d8.jsonl	1893256	1893256	1ffc784a2ac8e59060599d91de1201bc94e5ab3b3ac373ea0592590d5661d4fb
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1062/6fa9c927-1481-4414-8e2c-4a31e3a4fe38.jsonl	23721594	23721594	db59e82ff0f547a105d31747481f73c0ef825f534eff39613be7d15f65407602
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-552-2/ad717634-f426-42f0-9c1f-946738ad840b.jsonl	33415486	33415486	454e1c607089b29785431162954e266484221e875a23119ac685879ace5b20f8
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-issue-623/1c1c2b21-acc3-49fc-8778-c392f98cc18e.jsonl	16898699	16898699	7937e8309118e90a72ea34ab36e34b6f9e77e97191a96761c5eb09fed78eef71
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/5e7f092c-0cf3-42ba-8dc6-36b5383d2eeb.jsonl	2622532	2622532	4a354a2a46996d92a9957dcdfdd57080eefcd637579e88bc5436d9bdc41612f0
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/9ee742f5-3f64-4502-9a18-ed8f441a4af2.jsonl	3296382	3296382	758f1cf6aad79475e7fd2330ab23a5b9beb97a8eabbbaf590fdaf61968fc3a43
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-961/6b3c6507-3ba8-45f8-a92a-8b562146dd15.jsonl	26451252	26451252	73b55307859751bbd7e6f9ed18c39c23260a00e1810a2091a0f2f764d66ade21
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/625f6a7b-7971-4b52-ad17-b49fe9ce4846.jsonl	2075398	2075398	ea2a1c637d5821b990e1aecea373a3e2d7725f534c88f5c1b77f3904372a71b4
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/28b19d30-a3b4-49b7-ac98-965daf1bc0c2.jsonl	2316674	2316674	0d2254b66f42d5e3ed45f7a8f8d7052e320cb6c4847a9dfbdc08ba04da871890
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1350-o1/703b132e-274f-4b19-a4e7-678b47d056a6.jsonl	6251850	6251850	d23484a484971be89891861c05f0699a5e4d8135e21ef3d03d5b7c35117545a6
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1077/e0a8ab2f-b5fa-435e-8698-c167de84ae9f.jsonl	4043772	4043772	46af2355a93a5d4e1f24acc5c1f80ceefea5a3f7598881d3e23ad9972ecac881
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0573c217-b0b1-4f02-b46d-85357b2ba0f1.jsonl	1292370	1292370	8dfcc9b6ce9d4eeb99854aef0903f828e44764077d878421a4af068bd93049e0
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-Coordinator/8c880f7f-674a-4040-a70e-81332c4775f1.jsonl	1416989	1416989	93bee86eb8cef7ad2a605188dc79d25d26e7da662455bd7bafc1095896077dda
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1414/daee38a7-b576-4864-8002-7be51653257c.jsonl	35530735	35530735	8bd8d978578876c8b4a8ed74b1791d5f74c0b5a7fe96d326b1f93d37e373943f
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1319/c74a4890-3031-482a-9de9-76b2d7cdedfe.jsonl	26338954	26338954	7c6ba4b9a7f17efb2c14f1edd32c0c6b9edbaff972611c75c0807132009bc271
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Ironeye-reports/de1348ff-d7a8-48d9-bfad-87d21c4a301a.jsonl	8744297	8744297	a02f430573dab4915b53f34b68f29d6ef5e9a6ee0922a7a4aa5cf078b4042cdd
+/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Ironeye-reports/f110069a-4ae9-4532-b301-0e122af64472.jsonl	3217256	3217256	838a775de0fd5b43850b775b61da73ab9afc1c38ad25a5d7c013122847c35258


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no symbol whose definition, signature or behaviour changed has a dependent outside the touched files.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
