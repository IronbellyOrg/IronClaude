a60ff57103829c6cbe85be277b09a70b371c1262
Review one task for spec compliance.

Task brief: Task 4 (T4) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Convert the ten assignment-form early-exit sites in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh

Depends on: Task 3

These ten sites do not cause the refusal (the captured value is correct and the status is unused), so each conversion must give byte-identical output. Edit each named line explicitly. Line 130: build the value from a here-string and read all input, line=$(grep -E "^$item " <<<"$input" | sed -n 1p). Line 139: why=$(tr ' ' '\n' <<<"$line" | sed -n 's/^why=//p' | sed -n 1p). Line 304: hit=$(awk -F'\t' -v l="$login" '$1 == l {print $2; exit}' <<<"$PERM_CACHE") (the original printf had no trailing newline and the here-string adds one blank record; an empty key cannot match a non-empty login, so the result is unchanged). Line 559: err=$(grep '^ERR ' <<<"$out" | sed -n 1p). Lines 572, 583 and 595: feed "$table" to the existing awk program by here-string instead of printf, keeping the awk program text including exit unchanged. Line 616: capture the gh api output first (name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null)), then keep only its first line with parameter expansion (name=${name%%$'\n'*}) and strip carriage returns (name=${name//$'\r'/}), so the former tr -d '\r' step is preserved. Put the gh api capture on its own line, and replace the key text at tests/skills/test_worker_contract.py line 3589 (the old text of line 616) with that capture line's exact stripped text, keeping the row's value unchanged. Line 783: PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ") followed by PR_TITLE=${PR_TITLE%%$'\n'*}. Line 1044: word=$(sed -n 1p <<<"$out" | awk '{print $1}'). For every site check that empty input, input with no match, a missing trailing newline and an empty first line give the same result as before, and that no here-string or comment adds a banned word or dash. Then run make sync-dev (stage src/ only, never the .claude copies)."

Acceptance criteria (ids in source order):
T4.AC1: The ten lines 130, 139, 304, 559, 572, 583, 595, 616, 783 and 1044 read as specified above, bash -n reports no error, and set -u -o pipefail at line 34 is unchanged.
T4.AC2: The whole closeout test files pass: tests/skills/test_closeout_protocol.py and tests/commands/test_closeout_command.py, output in ./artifacts/t4-closeout-run.log.
T4.AC3: uv run pytest tests/skills/test_worker_contract.py -k "write_verb or classification" -v passes, output in ./artifacts/t4-worker-contract-run.log: test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries both pass with the replaced row.
T4.AC4: make sync-dev has run and make verify-sync passes.
T4.AC5: Callers still work: line 130 and 139 are inside cmd_check (called at line 1193), 559 inside verdict_load (812), 572, 583 and 595 inside verdict_load, 304 inside the permission lookup used by the marker gate, 616 inside merger_name, 783 inside the issue step, 1044 inside the entry step; the tests of those steps (check, marker gate, issue, entry) pass unchanged.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: a60ff57103829c6cbe85be277b09a70b371c1262
Diff against the start snapshot: (git diff of the start snapshot tree against the working tree, limited to src and tests; two tracked files changed: settle.sh with 10 sites changed, and tests/skills/test_worker_contract.py with one row key. The start snapshot already holds Tasks 1 to 3. The task line numbers are those of the file before this task; after the edit line 616 holds the capture line and lines 617 and 618 the two expansions. Untracked task-owned evidence files, readable by path under /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/ : t4-closeout-run.log, t4-worker-contract-run.log, t4-equivalence.sh and t4-equivalence.log (the old and new form of every site compared on empty, no-match, no-trailing-newline and empty-first-line inputs). The .claude mirror copies are gitignored output of make sync-dev and are not in the diff.)

diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
-        line=$(printf '%s\n' "$input" | grep -E "^$item " | head -n 1)
+        line=$(grep -E "^$item " <<<"$input" | sed -n 1p)
-                why=$(printf '%s\n' "$line" | tr ' ' '\n' | sed -n 's/^why=//p' | head -n 1)
+                why=$(tr ' ' '\n' <<<"$line" | sed -n 's/^why=//p' | sed -n 1p)
-    hit=$(printf '%s' "$PERM_CACHE" | awk -F'\t' -v l="$login" '$1 == l {print $2; exit}')
+    hit=$(awk -F'\t' -v l="$login" '$1 == l {print $2; exit}' <<<"$PERM_CACHE")
-        err=$(printf '%s\n' "$out" | grep '^ERR ' | head -n 1)
+        err=$(grep '^ERR ' <<<"$out" | sed -n 1p)
-        st=$(printf '%s\n' "$table" | awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $3; exit}')
+        st=$(awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $3; exit}' <<<"$table")
-        st=$(printf '%s\n' "$table" | awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $4; exit}')
+        st=$(awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $4; exit}' <<<"$table")
-                st=$(printf '%s\n' "$table" | awk -F'\t' -v n="$n" '$1 == "H" && $2 == n {print $3; exit}')
+                st=$(awk -F'\t' -v n="$n" '$1 == "H" && $2 == n {print $3; exit}' <<<"$table")
-    name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null | head -n 1 | tr -d '\r')
+    name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null)
+    name=${name%%$'\n'*}
+    name=${name//$'\r'/}
-    PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ" | head -n 1)
+    PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ")
+    PR_TITLE=${PR_TITLE%%$'\n'*}
-    word=$(printf '%s\n' "$out" | head -n 1 | awk '{print $1}')
+    word=$(sed -n 1p <<<"$out" | awk '{print $1}')
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
-        "name=$(gh api \"users/$login\" --jq .name </dev/null 2>/dev/null | head -n 1 | tr -d '\\r')",
+        'name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null)',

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
