05caec8d657f57d958e22a5a702c9f42e8d72b0f
Review one task for spec compliance.

Task brief: ## Task 1: Replace the per-path pairwise loop in `_dedupe_announcements` with an index

Edit `src/superclaude/cli/sweep/asks.py`, function `_dedupe_announcements` (currently lines 558 to 608; the block to replace is lines 575 to 607, which build `by_path` and then loop `for c, block, answered in by_path.get(_norm_path(path), []):` for each file ask). Read the function first: the docstring (lines 565 to 569) states the behaviour that must be kept; `humans` (line 574) is the sorted list of record positions of a person's replies; `_any_between` (line 630) is used elsewhere and stays.

Build, in one pass over `asks` (open announcements, answered flag false) and `answered_dispatch` (answered flag true), a dict `slots` keyed by `(path, exchange)` whose value maps a normalised block to `[answered flag, list of open ask ids]`. Keep the existing filter `c.kind in ("marker", "dispatch")`, the block computed as `_norm_block(_strip_marker(c.question))` and the path set `{_norm_path(token) for token in ask_format.parse(c.question)["evidence"]}` (a candidate naming several paths gets one entry per path). The exchange number of a record position `k` is `bisect_right(humans, k)` (import `bisect_right` from `bisect` next to the existing `bisect_right` use; check the module imports first). A candidate whose uuid is missing from `index` (`index.get(c.record_uuid)` is None) gets no entry, as the old loop skipped it.

For each file ask `f`: `m = index.get(f.record_uuid)`; the slot is None when `m` is None, else `slots.get((_norm_path(f.source_path or ""), bisect_right(humans, m)))`. `named` means the slot exists. The entry of the file ask's own block (`_norm_block(_strip_marker(f.question))`) tells whether an answered equal announcement exists (the file ask is then removed, as before) and which open equal announcements are added to `drop`. Add the open ids of a block to `drop` once per key with a consume-once step (clearing the id list after adding is safe; never delete the slot entry or the answered flag, because a second equal file ask in the same exchange still needs them). A kept file ask gets `replace(f, quality=_merge_ids(f.quality, ("unannounced",)))` only when the slot does not exist. Keep the return line `[a for a in asks if a.ask_id not in drop] + kept_files` unchanged.

Add a short comment above the exchange computation naming the invariant the equivalence rests on: every announcement and file ask comes from an assistant record (asks.py lines 104, 369 and 496) while a person's reply is a user record (line 85), so the strict `_any_between(humans, lo, hi)` is false exactly when the two exchange numbers are equal. Update the comment at lines 572 and 573 (it says a file ask meets only the announcements that name its path) so it describes the new index. Do not add a cap constant.

Acceptance criteria:
- T1.AC1: `_dedupe_announcements` no longer contains a loop over all announcements of a path for each file ask; it builds one `slots` index and reads one slot per file ask; the comment naming the assistant-record invariant is present above the exchange computation.
- T1.AC2: The `c.kind in ("marker", "dispatch")` filter is kept; a candidate or file ask whose uuid is missing from `index` gets no slot, and a file ask with a missing uuid or with `source_path` None is kept with `unannounced`.
- T1.AC3: `uv run pytest tests/sweep -q` passes with the existing tests unchanged, including `test_announcement_matching_stays_fast_for_hundreds_of_pairs` and the announcement cases at tests/sweep/test_asks.py lines 1401 to 1500.
- T1.AC4: The dependents of `_dedupe_announcements` still pass: `uv run pytest tests/asks -q` passes, and `uv run pytest tests/paid/test_harness.py -q -k test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote` passes or is skipped by the repository's own marker without a failure.
- T1.AC5: `uv run ruff check src/superclaude/cli/sweep/asks.py` reports no finding.
Global constraints: ## Constraints
- Scope is item 1 of issue 1451 only. Do not touch the ask-format hook (src/superclaude/hooks/), the launch-prompt template, `tests/skills/`, or anything outside `src/superclaude/cli/sweep/asks.py` and `tests/sweep/test_asks.py`.
- The result of `_dedupe_announcements` must not change for any input in which every ask sits on an assistant record (D-1): same kept asks, same order (the returned list is the kept announcements and asks in their existing order, followed by the kept file asks), same `quality` values. Do not cap the number of announcements compared per path (the issue's latest-20 suggestion is rejected in `./source.md`, Summary).
- Signature and return type of `_dedupe_announcements` stay as they are (it is called by `detect_asks` in the same file and by tests); `detect_asks`, `probes.py` and `decision_ingest.py` need no edit.
- All Python commands run through `uv run`. Do not stage or commit anything under `.claude/`.
Start sha: 05caec8d657f57d958e22a5a702c9f42e8d72b0f
Diff against the start snapshot: (the output of `git diff 05caec8d657f57d958e22a5a702c9f42e8d72b0f -- src/superclaude/cli/sweep/asks.py`, the full text is the file /tmp/t1.diff)
@@ -569,41 +569,53 @@ def _dedupe_announcements(
-    # Each announcement is parsed once and indexed by the file path its Evidence line names, so a file
-    # ask meets only the announcements that name its path, and a person's reply is a binary search.
+    # Each announcement is parsed once and filed under (the file path its Evidence line names, its
+    # exchange), then under its normalised block, so a file ask reads one slot instead of meeting every
+    # announcement of its path. The exchange of a record at position k is the number of a person's
+    # replies at or before k. Every announcement and file ask comes from an assistant record (lines 104,
+    # 369 and 496) while a person's reply is a user record (line 85), so the strict ``_any_between(humans,
+    # lo, hi)`` is false exactly when the two exchange numbers are equal.
     humans = [k for k, r in enumerate(records) if _is_human_reply(r)]
-    by_path: dict[str, list[tuple[AskEvidence, str, bool]]] = {}
+    # slots[(path, exchange)][block] = [an answered announcement has this block, open announcement ids]
+    slots: dict[tuple[str, int], dict[str, list]] = {}
     (loop over asks and answered_dispatch: the kind filter, then `n = index.get(c.record_uuid)` and `if n is None: continue`, `exchange = bisect_right(humans, n)`, the block, the path set, then `slots.setdefault((named_path, exchange), {}).setdefault(block, [False, []])` and `entry[0] = True` when answered else `entry[1].append(c.ask_id)`)
     (loop over files: `m = index.get(f.record_uuid)`; `slot` is None when m is None else `slots.get((_norm_path(f.source_path or ""), bisect_right(humans, m)))`; `entry` is the slot's entry for the file ask's block; `removed = entry[0]`, `drop.update(entry[1])`, `entry[1].clear()`; a removed file ask is skipped; a kept file ask gets `unannounced` only when `slot is None`; the old per-candidate loop with `_any_between` is gone)
     return [a for a in asks if a.ask_id not in drop] + kept_files   (unchanged)
Codegraph context: index_state: fresh; checked_at: 2026-12-21T21:23:47Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1451; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1451. Call codegraph only when index_state: fresh, never to widen scope. Dependents of `_dedupe_announcements` not in the diff (Q2b): `detect_asks` (src/superclaude/cli/sweep/asks.py:758, same file, call unchanged); no other production caller; tests call it directly.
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
