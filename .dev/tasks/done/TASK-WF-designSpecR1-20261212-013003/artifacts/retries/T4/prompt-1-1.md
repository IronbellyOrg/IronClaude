073912d4b92db79c3f3c0653e31ba2b5355a1c64
Review one task for spec compliance.

Task brief: ## Task 4: Add classified errors and head confirmation to set-draft-state.sh

Edit `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh`, extend `tests/pr_submit/test_set_draft_state.py` (the file exists) and `tests/skills/test_worker_contract.py` (the `WRITE_VERB_CLASSIFICATION` keys for this script). Source section 6.1.

Keep the single-line JSON contract, the `OPEN` precondition, the short-circuit when the PR is already in the target state (a `changed:false` answer and no mutation), and idempotency. Capture the stderr of the mutation (the two `gh pr ready` calls) and of the read (`fetch_view`) instead of discarding it. Add two fields to every `--to` and `--read` JSON line: `error_class`, one of `rate_limited`, `permission`, `auth`, `not_found`, `unknown` (null when `ok` is true), chosen by a case-insensitive match of the captured text (rate limit; resource not accessible, or must have write or admin; bad credentials or authentication; not found or 404; anything else), and `detail`, the first 300 characters with control characters collapsed to spaces (null when none). Do the 300-character cut and the control-character collapse inside `jq`, so the script still prints exactly one JSON line. Add an optional argument `--expect-head <sha>` valid with `--to`: after the mutation and the verify read, add `head_matches` (`true`, `false`, or `null` when the flag is absent); a `false` keeps `ok` true because the state was reached. With the flag present, the `changed:false` short-circuit also prints `head_matches`, computed from the `headRefOid` it already read. A non-zero mutation answer never proves the mutation did not land, so `mutation_failed` and `verify_failed` stay as they are. Also update the header comment of the script (its Purpose, Usage and Output lines, near its lines 6 to 23): the guard holds the PR as a draft from create or attach until the final decision, not while a fix cycle runs, and the usage and output lines name `--expect-head`, `error_class`, `detail` and `head_matches`.

The script's lines are whole-line keys of the write-verb classification table in `tests/skills/test_worker_contract.py` (near lines 3717, 3733 and 3741; the line near 3725 stays byte-identical because the script line it keys, near line 94, is not edited). Swap the three keys for the edited lines, keep any new comment lines free of the words `gh pr` and `gh api`, add a row for any added line that carries a `gh` or `git` write verb, and run the classification tests.

Extend the fake `gh` (`FakeGh`) in `tests/pr_submit/test_set_draft_state.py` with queued ready failures, a failing verify read, a head that changes between the first read and the verify read, and handlers for `pr create`, `pr list --head` and the issue-comment post, each recorded in its call log (today any other call fails with "unexpected gh call"). Update the pinned field sets `READ_FIELDS` and `TO_FIELDS` (and the whole-dict assertions `set(run.json) == READ_FIELDS` and `== TO_FIELDS`) for the new fields, and add: one stderr sample per `error_class`; `detail` boundaries (empty, exactly 300, 301, multi-line and non-ASCII stderr, each still one JSON line); `--expect-head` with a match and with a mismatch, on the mutation path and on the short-circuit path; and the unchanged short-circuit.

Covers: REQ-1047004, REQ-1047009

Acceptance criteria:
- T4.AC1: `uv run pytest tests/pr_submit/test_set_draft_state.py -v` passes with the new cases.
- T4.AC2: `uv run pytest tests/skills/test_worker_contract.py -v -k "classified or stale"` passes.
- T4.AC3: A failing `gh pr ready` whose stderr contains "rate limit" yields `ok:false`, `error:"mutation_failed"`, `error_class:"rate_limited"` and a non-empty `detail` no longer than 300 characters.
- T4.AC4: A successful `--to ready --expect-head <sha>` where the PR head differs prints `ok:true`, `changed:true`, `head_matches:false`; without the flag it prints `head_matches:null`; the short-circuit with the flag also prints `head_matches`.
- T4.AC5: The script still contains no merge command and every `gh` call still carries `--repo "$REPO"` or a `repos/${REPO}/` path.
Global constraints: ## Constraints
- Python work uses UV only: `uv run pytest <path> -v`, never bare `python`, `python -m` or `pip`.
- Edit primitives under `src/superclaude/` (commands, skills, refs) and docs under `docs/`, then run `make sync-dev`. At the commit step stage `src/`, `docs/`, `tests/` and `.dev/tasks`; never stage anything under `.claude/` (only `.claude/settings.json` is tracked), never use `git add -f` on a `.claude/` path, and never stage `.dev/issues/`.
- `src/superclaude/pr_submit/merge_guard.py` stays a pure decision core: no I/O, imports only `__future__`, `re`, `dataclasses`, `enum` and `.conflicts`, and no line may contain the words `gh` or `git` (tests `test_module_has_no_version_control_or_hosting_command_word` and `test_module_imports_only_the_allowed_modules` in `tests/pr_submit/test_merge_guard.py`). No docstring line may start with `from ` or `import ` at column 0.
- `tests/pr_submit/test_static_grep.py` holds a second purity set: `merge_guard.py`, `refs/state-machine.md` and `refs/loop-guard.md` contain zero `gh` or `git` tokens, so any sentence added to those files avoids both words. `refs/review-retrigger.md`, `refs/merge-guard.md` and `refs/thread-reply.md` are outside that set, but every `gh` line in them stays repo-scoped.
- No new run-log event type (the enum in `src/superclaude/pr_submit/models.py` stays at 45 members), no new `MonitorState`, no FSM transition, no change to `src/superclaude/pr_submit/fsm.py` other than a comment-only edit of the stale merge-guard sentence near its lines 41 to 42, no change to `src/superclaude/pr_submit/loop_guard.py`, and one round counter only.
- The skill never merges and never enables auto-merge. The merge command, its auto flag and its admin flag appear nowhere under `src/superclaude/skills/sc-pr-submit-protocol/`, and the prose says "never merges, never enables auto-merge" without those literals.
- Levels 0 to 2 and `--merge-guard off` make no draft or ready call, post no initial trigger and add no `--draft`; a draft a person owned before the run is never marked ready by the run.
- Installed primitives (the skill, its refs, the command file) never tell an agent to read or verify another primitive through a `src/superclaude/...` path; maintainer notes about editing this repository are the only exception.
- The disposable-pull-request probe (rows D1 to D8 of the source) is the owner's step and is not run by this plan. Every probe cell of the three reviewer rows ships as `unknown`, the CI row's two cells are `not applicable`, and the pull request body states that release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified.
- Issues 1153 (shared pull-request state read), 956 and 618 were all open on 2026-12-11. Task 1 records their state in `./artifacts/preflight.md`. If 1153 has not landed, the plan builds on the existing `--read` and `GuardRead` as the source says. The preflight artifact ends with a "PR body notes" section (the state of 1153, the note that its author must wrap or equal `GuardRead`, and the sentence that gates G4 and G5 stay unverified) for the later pull request step to paste. Never rebase in the middle of this plan: any merge of `origin/integration` happens at the commit step.
- Line numbers quoted in a task come from reads made while the design and the plan were written and drift: re-locate each by its quoted text before editing.
- Pull requests target `IronbellyOrg/IronClaude` only, through `/sc:pr-submit --monitor 3`; this plan opens none.
Start sha: 073912d4b92db79c3f3c0653e31ba2b5355a1c64
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t4-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t4-lint.log
new file mode 100644
index 000000000..f3cb02cda
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t4-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+72 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t4-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t4-tests.log
new file mode 100644
index 000000000..46ccaf331
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t4-tests.log
@@ -0,0 +1,8 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+======================= 3687 passed, 1 skipped in 57.60s =======================
+tests/skills/test_worker_contract.py ...                                 [100%]
+
+===================== 79 passed, 1230 deselected in 3.48s ======================
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh b/src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh
index 8e6190b4d..32d3bc89b 100755
--- a/src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh
+++ b/src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh
@@ -3,28 +3,39 @@
 # set-draft-state.sh — read or set the draft state of a pull request for the
 # sc:pr-submit merge guard (issue #375).
 #
-# Purpose : The merge guard turns a PR into a draft while a fix cycle runs and marks
-#           it ready again once the fix push is confirmed. All GitHub I/O of that
+# Purpose : The merge guard holds the PR as a draft from create or attach until the
+#           run's final decision, then marks it ready once. All GitHub I/O of that
 #           guard is isolated here; the decisions live in the pure module
 #           superclaude.pr_submit.merge_guard (NFR-6). Every call is idempotent, so
 #           a retry or a resume re-issue is safe.
 # Usage   : set-draft-state.sh --pr <N> [--repo <owner/repo>] --read
 #           set-draft-state.sh --pr <N> [--repo <owner/repo>] --to draft|ready
+#                              [--expect-head <sha>]
 # Output  : exactly one JSON line on stdout.
 #           --read : {"ok":true,"state":"OPEN","isDraft":false,"headRefOid":"<sha>",
 #                     "autoMergeRequest":false,"transitions":3,"complete":true,
-#                     "error":null}. When only the timeline call fails the line has
-#                     "transitions":null and "complete":false.
+#                     "error":null,"error_class":null,"detail":null}. When only the
+#                     timeline call fails the line has "transitions":null and
+#                     "complete":false.
 #           --to   : {"ok":true,"state":"OPEN","isDraft":true,"headRefOid":"<sha>",
-#                     "changed":true,"error":null}. The state is read first: a PR that
+#                     "changed":true,"error":null,"error_class":null,"detail":null,
+#                     "head_matches":null}. The state is read first: a PR that
 #                     is not OPEN gives "ok":false and "error":"not_open"; a PR already
 #                     in the target state gives "changed":false and no mutation; after
 #                     a mutation the state is read again and a mismatch gives
 #                     "error":"verify_failed".
+#           error_class : null when "ok" is true; otherwise rate_limited, permission,
+#                     auth, not_found or unknown, chosen from the text the failed CLI
+#                     call printed. detail : the first 300 characters of that text with
+#                     control characters collapsed to spaces, or null when there is none.
+#           head_matches : with --expect-head <sha>, whether the head the last read
+#                     saw equals <sha> (true or false; a false keeps "ok" true because
+#                     the state was reached, and the no-change answer prints it too);
+#                     null without the flag and on every failure line.
 # Exit    : 0 on success; 1 when a CLI call fails or a check fails (the JSON line is
 #           still printed, with "ok":false); 2 on usage error (missing or non-numeric
-#           --pr, missing mode, unknown argument); 127 when the CLI or jq is missing
-#           (an environment failure, not misuse).
+#           --pr, missing mode, unknown argument, --expect-head without --to); 127 when
+#           the CLI or jq is missing (an environment failure, not misuse).
 # Spec    : the merge-guard protocol reference (refs/merge-guard.md). The repo is the
 #           RESOLVED origin owner/repo, never the upstream parent: every call carries
 #           --repo "$REPO" or a repos/${REPO}/... path.
@@ -37,6 +48,7 @@ PR=""
 REPO=""
 MODE=""
 TO=""
+EXPECT=""
 while [ $# -gt 0 ]; do
     case "$1" in
         --pr) [ $# -ge 2 ] || die "missing value for --pr <N>" 2; PR="$2"; shift 2 ;;
@@ -46,6 +58,10 @@ while [ $# -gt 0 ]; do
             [ $# -ge 2 ] || die "missing value for --to draft|ready" 2
             case "$2" in draft|ready) ;; *) die "invalid --to value (must be draft or ready): $2" 2 ;; esac
             MODE="to"; TO="$2"; shift 2 ;;
+        --expect-head)
+            [ $# -ge 2 ] || die "missing value for --expect-head <sha>" 2
+            [ -n "$2" ] || die "empty value for --expect-head <sha>" 2
+            EXPECT="$2"; shift 2 ;;
         *) die "unknown argument: $1" 2 ;;
     esac
 done
@@ -53,6 +69,7 @@ done
 [ -n "$PR" ] || die "missing required --pr <N>" 2
 case "$PR" in ''|*[!0-9]*) die "invalid --pr value (must be a positive integer): $PR" 2 ;; esac
 [ -n "$MODE" ] || die "missing mode (--read or --to draft|ready)" 2
+[ -z "$EXPECT" ] || [ "$MODE" = "to" ] || die "--expect-head is valid only with --to" 2
 command -v gh >/dev/null 2>&1 || die "gh CLI not found on PATH" 127
 command -v jq >/dev/null 2>&1 || die "jq not found on PATH" 127
 
@@ -61,28 +78,62 @@ REPO="${REPO:-$(git remote get-url origin 2>/dev/null | sed -E 's#^ssh://[^/]+/#
 [ -n "$REPO" ] || REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || true)"
 [ -n "$REPO" ] || die "could not resolve target repo (pass --repo <owner/repo>)" 2
 
+# The text a failed CLI call printed on stderr goes to this file, then into ERR_TEXT.
+ERRF="$(mktemp)" || die "could not create a temporary file" 1
+trap 'rm -f "$ERRF"' EXIT
+ERR_TEXT=""
+
 VIEW='{"state":null,"isDraft":null,"headRefOid":null,"autoMergeRequest":null}'
 
+# jq helpers shared by both JSON lines: the error class of a failure text, and its
+# detail (control characters collapsed to spaces, cut to 300 characters, null if blank).
+JQ_DEFS='
+def classify($t): ($t | ascii_downcase) as $l
+    | if ($l | test("rate limit")) then "rate_limited"
+      elif ($l | test("resource not accessible|must have (write|admin)")) then "permission"
+      elif ($l | test("bad credentials|authentication")) then "auth"
+      elif ($l | test("not found|404")) then "not_found"
+      else "unknown" end;
+def detail($t): ($t | gsub("[\u0001-\u001f\u007f]+"; " ")) as $c
+    | if ($c | test("^ *$")) then null else $c[0:300] end;
+'
+
+# Keep the stderr of the call that just failed.
+keep_err() { ERR_TEXT="$(cat "$ERRF" 2>/dev/null || true)"; }
+
 # Read the PR into VIEW; return 1 when the call fails or the answer has no state.
 fetch_view() {
     local answer
-    answer="$(gh pr view "$PR" --repo "$REPO" --json state,isDraft,headRefOid,autoMergeRequest 2>/dev/null)" || return 1
+    ERR_TEXT=""
+    answer="$(gh pr view "$PR" --repo "$REPO" --json state,isDraft,headRefOid,autoMergeRequest 2>"$ERRF")" || { keep_err; return 1; }
     printf '%s' "$answer" | jq -e 'has("state") and has("isDraft")' >/dev/null 2>&1 || return 1
     VIEW="$answer"
 }
 
+# "true", "false" or "null": whether the head in VIEW is the --expect-head sha.
+head_matches() {
+    if [ -z "$EXPECT" ]; then
+        printf 'null'
+    elif [ "$(jq -r '.headRefOid // ""' <<<"$VIEW")" = "$EXPECT" ]; then
+        printf 'true'
+    else
+        printf 'false'
+    fi
+}
+
 # One JSON line for --read. $1 = ok (true|false), $2 = transitions (number|null),
 # $3 = complete (true|false), $4 = error text (empty for none).
 emit_read() {
-    jq -c --argjson ok "$1" --argjson transitions "$2" --argjson complete "$3" --arg error "$4" \
-        '{ok:$ok,state:.state,isDraft:.isDraft,headRefOid:.headRefOid,autoMergeRequest:(.autoMergeRequest != null),transitions:$transitions,complete:$complete,error:(if $error == "" then null else $error end)}' \
+    jq -c --argjson ok "$1" --argjson transitions "$2" --argjson complete "$3" --arg error "$4" --arg text "$ERR_TEXT" \
+        "$JQ_DEFS"'{ok:$ok,state:.state,isDraft:.isDraft,headRefOid:.headRefOid,autoMergeRequest:(.autoMergeRequest != null),transitions:$transitions,complete:$complete,error:(if $error == "" then null else $error end),error_class:(if $ok then null else classify($text) end),detail:detail($text)}' \
         <<<"$VIEW"
 }
 
-# One JSON line for --to. $1 = ok (true|false), $2 = changed (true|false), $3 = error text.
+# One JSON line for --to. $1 = ok (true|false), $2 = changed (true|false), $3 = error text,
+# $4 = head_matches (true|false|null; null when omitted).
 emit_to() {
-    jq -c --argjson ok "$1" --argjson changed "$2" --arg error "$3" \
-        '{ok:$ok,state:.state,isDraft:.isDraft,headRefOid:.headRefOid,changed:$changed,error:(if $error == "" then null else $error end)}' \
+    jq -c --argjson ok "$1" --argjson changed "$2" --arg error "$3" --argjson hm "${4:-null}" --arg text "$ERR_TEXT" \
+        "$JQ_DEFS"'{ok:$ok,state:.state,isDraft:.isDraft,headRefOid:.headRefOid,changed:$changed,error:(if $error == "" then null else $error end),error_class:(if $ok then null else classify($text) end),detail:detail($text),head_matches:$hm}' \
         <<<"$VIEW"
 }
 
@@ -107,18 +158,18 @@ if [ "$(jq -r '.state' <<<"$VIEW")" != "OPEN" ]; then
     exit 1
 fi
 if [ "$(jq -r '.isDraft' <<<"$VIEW")" = "$want" ]; then
-    emit_to true false ""
+    emit_to true false "" "$(head_matches)"
     exit 0
 fi
 if [ "$TO" = "draft" ]; then
-    gh pr ready "$PR" --repo "$REPO" --undo >/dev/null 2>&1 || { emit_to false false mutation_failed; exit 1; }
+    gh pr ready "$PR" --repo "$REPO" --undo >/dev/null 2>"$ERRF" || { keep_err; emit_to false false mutation_failed; exit 1; }
 else
-    gh pr ready "$PR" --repo "$REPO" >/dev/null 2>&1 || { emit_to false false mutation_failed; exit 1; }
+    gh pr ready "$PR" --repo "$REPO" >/dev/null 2>"$ERRF" || { keep_err; emit_to false false mutation_failed; exit 1; }
 fi
 fetch_view || { emit_to false false verify_failed; exit 1; }
 if [ "$(jq -r '.isDraft' <<<"$VIEW")" != "$want" ]; then
     emit_to false false verify_failed
     exit 1
 fi
-emit_to true true ""
+emit_to true true "" "$(head_matches)"
 exit 0
diff --git a/tests/pr_submit/test_set_draft_state.py b/tests/pr_submit/test_set_draft_state.py
index f4dec8d34..e6c85162e 100644
--- a/tests/pr_submit/test_set_draft_state.py
+++ b/tests/pr_submit/test_set_draft_state.py
@@ -39,15 +39,40 @@ dir="${FAKE_GH_DIR:?}"
 printf '%s\n' "$*" >> "$dir/calls.log"
 case "$1 $2" in
   "pr view")
-    [ -e "$dir/fail_view" ] && exit 1
+    if [ -e "$dir/fail_view" ] || { [ -e "$dir/fail_verify_view" ] && [ -e "$dir/ready_done" ]; }; then
+      cat "$dir/view_stderr" >&2 2>/dev/null
+      exit 1
+    fi
     cat "$dir/view.json" ;;
   "pr ready")
-    [ -e "$dir/fail_ready" ] && exit 1
+    left="$(cat "$dir/ready_failures" 2>/dev/null || echo 0)"
+    if [ "$left" -gt 0 ]; then
+      echo $((left - 1)) > "$dir/ready_failures"
+      cat "$dir/ready_stderr" >&2 2>/dev/null
+      exit 1
+    fi
+    if [ -e "$dir/fail_ready" ]; then
+      cat "$dir/ready_stderr" >&2 2>/dev/null
+      exit 1
+    fi
+    : > "$dir/ready_done"
     if [ ! -e "$dir/no_effect" ]; then
       if [ "${*: -1}" = "--undo" ]; then draft=true; else draft=false; fi
       jq --argjson d "$draft" '.isDraft = $d' "$dir/view.json" > "$dir/view.tmp" \
         && mv "$dir/view.tmp" "$dir/view.json"
+      if [ -e "$dir/head_after_ready" ]; then
+        jq --arg h "$(cat "$dir/head_after_ready")" '.headRefOid = $h' "$dir/view.json" > "$dir/view.tmp" \
+          && mv "$dir/view.tmp" "$dir/view.json"
+      fi
     fi ;;
+  "pr create")
+    case "$*" in
+      *" --draft"*)
+        jq '.isDraft = true' "$dir/view.json" > "$dir/view.tmp" && mv "$dir/view.tmp" "$dir/view.json" ;;
+    esac
+    echo "https://github.com/acme/widgets/pull/$(cat "$dir/created_number" 2>/dev/null || echo 7)" ;;
+  "pr list") cat "$dir/list.json" 2>/dev/null || echo '[]' ;;
+  "api --method") echo '{"id": 9001}' ;;
   "api --paginate")
     [ -e "$dir/fail_timeline" ] && exit 1
     n="$(cat "$dir/timeline_count" 2>/dev/null || echo 0)"
@@ -58,7 +83,20 @@ case "$1 $2" in
 esac
 """
 
-_NEEDED_TOOLS = ("bash", "env", "jq", "wc", "tr", "sed", "git", "cat", "mv", "dirname")
+_NEEDED_TOOLS = (
+    "bash",
+    "env",
+    "jq",
+    "wc",
+    "tr",
+    "sed",
+    "git",
+    "cat",
+    "mv",
+    "dirname",
+    "mktemp",
+    "rm",
+)
 
 
 @dataclass
@@ -105,6 +143,27 @@ class FakeGh:
         (self.dir / "view.json").write_text(json.dumps(view), encoding="utf-8")
         (self.dir / "timeline_count").write_text(str(transitions), encoding="utf-8")
 
+    def write(self, name: str, text: str) -> None:
+        """Set one answer file of the fake (stderr text, queued failures, a head)."""
+        (self.dir / name).write_text(text, encoding="utf-8")
+
+    def fail_ready(self, stderr: str, times: int = 1) -> None:
+        """Make the next ``times`` ``pr ready`` calls fail, printing ``stderr``."""
+        self.write("ready_stderr", stderr)
+        self.write("ready_failures", str(times))
+
+    def gh(self, *args: str) -> Run:
+        """Call the fake ``gh`` directly (the handlers the script itself never uses)."""
+        env = {**os.environ, "FAKE_GH_DIR": str(self.dir)}
+        result = subprocess.run(
+            [str(self.bin / "gh"), *args],
+            env=env,
+            text=True,
+            capture_output=True,
+            timeout=30,
+        )
+        return Run(result.returncode, result.stdout, result.stderr)
+
     def flag(self, name: str, on: bool = True) -> None:
         path = self.dir / name
         if on:
@@ -173,8 +232,20 @@ READ_FIELDS = {
     "transitions",
     "complete",
     "error",
+    "error_class",
+    "detail",
+}
+TO_FIELDS = {
+    "ok",
+    "state",
+    "isDraft",
+    "headRefOid",
+    "changed",
+    "error",
+    "error_class",
+    "detail",
+    "head_matches",
 }
-TO_FIELDS = {"ok", "state", "isDraft", "headRefOid", "changed", "error"}
 
 
 # --- --read ------------------------------------------------------------------
@@ -194,6 +265,8 @@ def test_read_prints_one_json_line_with_every_field(fake_gh):
         "transitions": 3,
         "complete": True,
         "error": None,
+        "error_class": None,
+        "detail": None,
     }
 
 
@@ -320,6 +393,272 @@ def test_a_retry_after_a_landed_mutation_is_idempotent(fake_gh):
     assert len([c for c in fake_gh.calls() if c.startswith("pr ready")]) == 1
 
 
+# --- error_class and detail ----------------------------------------------------
+
+CLASS_SAMPLES = [
+    ("gh: API rate limit exceeded for user ID 1.", "rate_limited"),
+    ("GRAPHQL: SECONDARY RATE LIMIT hit", "rate_limited"),
+    (
+        "GraphQL: Resource not accessible by integration (updatePullRequest)",
+        "permission",
+    ),
+    ("HTTP 403: Must have admin rights to Repository.", "permission"),
+    ("must have write access to this repository", "permission"),
+    ("HTTP 401: Bad credentials (https://api.github.com/graphql)", "auth"),
+    ("gh: authentication required", "auth"),
+    ("gh: Not Found (HTTP 404)", "not_found"),
+    ("Could not resolve: 404", "not_found"),
+    ("dial tcp: network is unreachable", "unknown"),
+]
+
+
+@pytest.mark.parametrize(("stderr", "expected"), CLASS_SAMPLES)
+def test_a_failed_ready_call_is_classified_from_its_stderr(fake_gh, stderr, expected):
+    fake_gh.configure(is_draft=False)
+    fake_gh.fail_ready(stderr)
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert run.returncode == 1
+    assert set(run.json) == TO_FIELDS
+    assert run.json["ok"] is False
+    assert run.json["error"] == "mutation_failed"
+    assert run.json["error_class"] == expected
+    assert run.json["detail"] and len(run.json["detail"]) <= 300
+    assert run.json["detail"] == stderr
+
+
+@pytest.mark.parametrize(("stderr", "expected"), CLASS_SAMPLES)
+def test_a_failed_read_is_classified_from_its_stderr(fake_gh, stderr, expected):
+    fake_gh.write("view_stderr", stderr)
+    fake_gh.flag("fail_view")
+    for args in (["--read"], ["--to", "ready"]):
+        run = fake_gh.run("--pr", "7", "--repo", REPO, *args)
+        assert run.returncode == 1
+        assert run.json["error"] == "read_failed"
+        assert run.json["error_class"] == expected
+        assert run.json["detail"] == stderr
+
+
+def test_a_failed_verify_read_keeps_its_stderr(fake_gh):
+    fake_gh.configure(is_draft=False)
+    fake_gh.flag("fail_verify_view")
+    fake_gh.write("view_stderr", "HTTP 401: Bad credentials")
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert run.returncode == 1
+    assert run.json["error"] == "verify_failed"
+    assert run.json["error_class"] == "auth"
+    assert run.json["detail"] == "HTTP 401: Bad credentials"
+
+
+def test_a_failure_with_no_text_is_unknown_with_no_detail(fake_gh):
+    fake_gh.configure(is_draft=False)
+    fake_gh.flag("fail_ready")
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert run.json["error"] == "mutation_failed"
+    assert run.json["error_class"] == "unknown"
+    assert run.json["detail"] is None
+
+
+def test_checks_that_print_nothing_are_unknown_without_detail(fake_gh):
+    fake_gh.configure(state="MERGED", is_draft=False)
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert (run.json["error"], run.json["error_class"], run.json["detail"]) == (
+        "not_open",
+        "unknown",
+        None,
+    )
+    fake_gh.configure(is_draft=False)
+    fake_gh.flag("no_effect")
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert (run.json["error"], run.json["error_class"], run.json["detail"]) == (
+        "verify_failed",
+        "unknown",
+        None,
+    )
+
+
+def test_a_success_has_a_null_error_class_and_detail(fake_gh):
+    fake_gh.configure(is_draft=False, transitions=2)
+    fake_gh.write("view_stderr", "a warning that must not leak")
+    for args in (["--read"], ["--to", "draft"], ["--to", "draft"]):
+        run = fake_gh.run("--pr", "7", "--repo", REPO, *args)
+        assert run.returncode == 0, run.stderr
+        assert run.json["ok"] is True
+        assert run.json["error_class"] is None
+        assert run.json["detail"] is None
+
+
+def test_the_timeline_failure_alone_keeps_a_successful_read_clean(fake_gh):
+    fake_gh.flag("fail_timeline")
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read")
+    assert run.json["ok"] is True
+    assert (run.json["error_class"], run.json["detail"]) == (None, None)
+
+
+def _detail_for(fake_gh, stderr):
+    fake_gh.configure(is_draft=False)
+    fake_gh.fail_ready(stderr)
+    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert run.returncode == 1
+    return run.json["detail"]
+
+
+def test_detail_is_null_for_empty_text_and_blank_text(fake_gh):
+    assert _detail_for(fake_gh, "") is None
+    assert _detail_for(fake_gh, "\n\t \r\n") is None
+
+
+def test_detail_cut_is_exactly_300_characters(fake_gh):
+    assert _detail_for(fake_gh, "x" * 299) == "x" * 299
+    assert _detail_for(fake_gh, "x" * 300) == "x" * 300
+    assert _detail_for(fake_gh, "x" * 301) == "x" * 300
+    assert _detail_for(fake_gh, "y" * 5000) == "y" * 300
+
+
+def test_detail_collapses_control_characters_and_stays_one_line(fake_gh):
+    text = "gh: boom\nline two\r\n\tline three\x07\x1b[0m end"
+    detail = _detail_for(fake_gh, text)
+    assert detail == "gh: boom line two line three [0m end"
+    assert not any(ord(c) < 32 or ord(c) == 127 for c in detail)
+
+
+def test_detail_counts_characters_not_bytes_for_non_ascii_text(fake_gh):
+    text = "échec: " + "日本語" * 150
+    detail = _detail_for(fake_gh, text)
+    assert detail == text[:300]
+    assert len(detail) == 300
+
+
+# --- queued failures, a failing verify read and a moving head ---------------------
+
+
+def test_a_queued_ready_failure_clears_on_the_retry(fake_gh):
+    fake_gh.configure(is_draft=True)
+    fake_gh.fail_ready("API rate limit exceeded", times=1)
+    first = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
+    assert (first.json["ok"], first.json["error_class"]) == (False, "rate_limited")
+    again = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
+    assert again.returncode == 0, again.stderr
+    assert (again.json["ok"], again.json["changed"]) == (True, True)
+    assert len([c for c in fake_gh.calls() if c.startswith("pr ready")]) == 2
+
+
+# --- --expect-head ------------------------------------------------------------------
+
+OTHER = "b" * 40
+
+
+def test_without_expect_head_head_matches_is_null_on_every_line(fake_gh):
+    fake_gh.configure(is_draft=False)
+    changed = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    unchanged = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
+    assert changed.json["changed"] is True and changed.json["head_matches"] is None
+    assert unchanged.json["changed"] is False and unchanged.json["head_matches"] is None
+
+
+def test_expect_head_match_on_the_mutation_path(fake_gh):
+    fake_gh.configure(is_draft=True)
+    run = fake_gh.run(
+        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", HEAD
+    )
+    assert run.returncode == 0, run.stderr
+    assert (run.json["ok"], run.json["changed"], run.json["head_matches"]) == (
+        True,
+        True,
+        True,
+    )
+
+
+def test_expect_head_mismatch_keeps_ok_true_on_the_mutation_path(fake_gh):
+    fake_gh.configure(is_draft=True)
+    run = fake_gh.run(
+        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", OTHER
+    )
+    assert run.returncode == 0, run.stderr
+    assert (run.json["ok"], run.json["changed"], run.json["head_matches"]) == (
+        True,
+        True,
+        False,
+    )
+    assert run.json["error"] is None
+
+
+def test_expect_head_compares_the_head_of_the_verify_read(fake_gh):
+    """A push that lands between the first read and the verify read is not a match."""
+    fake_gh.configure(is_draft=True)
+    fake_gh.write("head_after_ready", OTHER)
+    run = fake_gh.run(
+        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", HEAD
+    )
+    assert run.returncode == 0, run.stderr
+    assert run.json["headRefOid"] == OTHER
+    assert (run.json["ok"], run.json["head_matches"]) == (True, False)
+
+
+@pytest.mark.parametrize(("expect", "matches"), [(HEAD, True), (OTHER, False)])
+def test_expect_head_on_the_short_circuit_path(fake_gh, expect, matches):
+    fake_gh.configure(is_draft=True)
+    run = fake_gh.run(
+        "--pr", "7", "--repo", REPO, "--to", "draft", "--expect-head", expect
+    )
+    assert run.returncode == 0, run.stderr
+    assert (run.json["ok"], run.json["changed"]) == (True, False)
+    assert run.json["head_matches"] is matches
+    assert not any(call.startswith("pr ready") for call in fake_gh.calls())
+
+
+def test_expect_head_is_null_on_a_failure_line(fake_gh):
+    fake_gh.configure(is_draft=True)
+    fake_gh.flag("fail_ready")
+    run = fake_gh.run(
+        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", HEAD
+    )
+    assert run.json["error"] == "mutation_failed"
+    assert run.json["head_matches"] is None
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["--read", "--expect-head", HEAD],
+        ["--expect-head", HEAD, "--read"],
+        ["--to", "draft", "--expect-head"],
+        ["--to", "draft", "--expect-head", ""],
+    ],
+)
+def test_expect_head_usage_errors_exit_2(fake_gh, args):
+    run = fake_gh.run("--pr", "7", "--repo", REPO, *args)
+    assert run.returncode == 2, run.stderr
+    assert run.stdout == ""
+    assert fake_gh.calls() == []
+
+
+# --- the fake handlers the other tests rely on --------------------------------------
+
+
+def test_the_fake_gh_answers_create_list_and_comment_and_logs_each(fake_gh):
+    fake_gh.configure(is_draft=False)
+    fake_gh.write("created_number", "12")
+    created = fake_gh.gh("pr", "create", "--repo", REPO, "--head", "feat", "--draft")
+    assert created.stdout.strip() == "https://github.com/acme/widgets/pull/12"
+    assert fake_gh.is_draft() is True
+    listed = fake_gh.gh("pr", "list", "--repo", REPO, "--head", "feat")
+    assert json.loads(listed.stdout) == []
+    fake_gh.write("list.json", json.dumps([{"number": 12}]))
+    listed = fake_gh.gh("pr", "list", "--repo", REPO, "--head", "feat")
+    assert json.loads(listed.stdout) == [{"number": 12}]
+    posted = fake_gh.gh(
+        "api", "--method", "POST", f"repos/{REPO}/issues/12/comments", "-f", "body=x"
+    )
+    assert json.loads(posted.stdout) == {"id": 9001}
+    calls = fake_gh.calls()
+    assert [c.split()[0:2] for c in calls] == [
+        ["pr", "create"],
+        ["pr", "list"],
+        ["pr", "list"],
+        ["api", "--method"],
+    ]
+
+
 # --- exit codes --------------------------------------------------------------
 
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 22416149b..4ba65fe2b 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3714,7 +3714,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh",
         "gh pr",
-        'answer="$(gh pr view "$PR" --repo "$REPO" --json state,isDraft,headRefOid,autoMergeRequest 2>/dev/null)" || return 1',
+        'answer="$(gh pr view "$PR" --repo "$REPO" --json state,isDraft,headRefOid,autoMergeRequest 2>"$ERRF")" || { keep_err; return 1; }',
     ): (
         "never-worker",
         "/sc:pr-submit is on the never-as-worker list (decision D3); its PR, poll and reply calls never run in a worker",
@@ -3730,7 +3730,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh",
         "gh pr",
-        'gh pr ready "$PR" --repo "$REPO" --undo >/dev/null 2>&1 || { emit_to false false mutation_failed; exit 1; }',
+        'gh pr ready "$PR" --repo "$REPO" --undo >/dev/null 2>"$ERRF" || { keep_err; emit_to false false mutation_failed; exit 1; }',
     ): (
         "never-worker",
         "/sc:pr-submit is on the never-as-worker list (decision D3); its PR, poll and reply calls never run in a worker",
@@ -3738,7 +3738,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh",
         "gh pr",
-        'gh pr ready "$PR" --repo "$REPO" >/dev/null 2>&1 || { emit_to false false mutation_failed; exit 1; }',
+        'gh pr ready "$PR" --repo "$REPO" >/dev/null 2>"$ERRF" || { keep_err; emit_to false false mutation_failed; exit 1; }',
     ): (
         "never-worker",
         "/sc:pr-submit is on the never-as-worker list (decision D3); its PR, poll and reply calls never run in a worker",

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- set-draft-state.sh (changed): callers are prose only, `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and SKILL.md (rewritten in Tasks 8 and 9), plus tests `tests/pr_submit/test_merge_guard_scenarios.py` and `tests/pr_submit/test_merge_guard_protocol.py` which import `FakeGh` from `tests/pr_submit/test_set_draft_state.py` (all existing scenario tests still pass in the full run, log t4-tests.log).
- `tests/pr_submit/test_static_grep.py` scans the script for repo-scoped gh calls and passes.
- `tests/skills/test_worker_contract.py` classification table: the three edited script lines are re-keyed in the diff; the timeline line (not edited) keeps its key.
- tests/skills/test_issue_*.py define their own fake CLIs and do not import this FakeGh.
- Not reached by Task 4 on purpose: the Guarded driver (Task 5), scenarios (Tasks 6 and 7), prose (Tasks 8 to 10).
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
