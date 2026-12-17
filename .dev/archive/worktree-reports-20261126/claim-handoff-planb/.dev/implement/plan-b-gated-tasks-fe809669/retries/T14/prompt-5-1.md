fbaf488bd19966f5cecd45ddca1e34d45455242c
Review one task for spec compliance.

Task brief: ## Task 14: Change the guard so a bound worker can ask and be released

Depends on: Task 13

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh` and the guard tests `tests/hooks/test_launch_level_guard.py` (73 approval-related mentions), `tests/hooks/test_launch_level_guard_with_identity.py`, `tests/hooks/test_launch_level_observations.py` and `tests/hooks/test_launch_level_guard_l2_tokens.py` (which requires the plugin copy `plugins/superclaude/hooks/scripts/launch-level-guard.sh` to be byte-identical to the source guard, :149-151, so that copy changes in the same commit), plus a coordinator-side release helper chosen in Task 13. The allow-list for `orca` words (guard lines 474-478) gains only `orchestration send` and `orchestration ask`, only for a bound session; every other orca word stays an ESCAPE block. The release route chosen in Task 13 is implemented. Binding a worker to the guard in production (the brief's marker line and the `pending` subcommand the coordinator calls) is Task 15, a separate reviewable change that depends on this one. So that the release of a bound worker is complete and tested here, the hook tests of this task bind their test worker the way the guard binds any session: a first prompt that holds `[sc-launch:v1:<32 hex>]` and a matching `pending/<nonce>` record written by the test (`launch-level-guard.sh:318-330`, `:376-387`), never a `sessions/<id>` file written by hand. The guard still blocks commit, push, merge, GitHub writes and `/sc:implement` until the release, and the pre-push hook (`launch-level-pre-push.sh`) is unchanged.

Start condition: waits on Task 13, which chooses the release route (Q38 stands at its default until then). Required before the flow is used on any issue other than the one G1 test issue.

Acceptance criteria:
- T14.AC1: The hook tests create the bound worker through the marker path (a prompt holding the marker and a pending record), and one test runs the whole chain on that worker: bound, `orchestration send` and `ask` allowed, `/sc:implement` blocked, release, `/sc:implement` allowed.
- T14.AC2: A bound worker session in the hook tests can run `orchestration send` and `ask` to the coordinator address chosen in Task 13 and is still blocked from `git push`, `gh pr create`, `/sc:implement` and every other orca verb.
- T14.AC3: Negative test (when Task 13 chose the coordinator-only address rule): a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked; when Task 13 instead recorded the residual risk, a test pins that sentence in the design note.
- T14.AC4: After the release step the worker can run `/sc:implement`; before it, it cannot; a forged release from the worker's own session is blocked as tampering (LL-TAMPER).
- T14.AC5: `uv run pytest tests/hooks/ -k launch_level -v` passes with all existing cases unchanged, including the byte-identity test of the plugin copy.
Global constraints: 
- Plan only. This is Plan B of two; Plan A (package `TASK-WF-planDecision6BFo-20261114-174909`) holds Tasks 16, 1, 2, 8, 3 to 7 and 19. The owner decisions are answered in Plan A Task 19; what stays open are facts the first live test must measure (Plan A Task 8). Task numbers are stable across both plans, so they are not contiguous here.
- File order is the gate. `/sc:implement` runs items in file order and ignores `Depends on` and `Start condition` text, so Task 20 (the owner-run gate: the first live test run and recorded in docs/designs/issue-pipeline-fu1.md) comes first and no later item runs before the owner has recorded it. This file has no managed-plan front matter on purpose, so `/sc:implement` cannot run it as a managed plan; run it only on the owner's separate go (it is already in its own package, so Plan A's archive does not touch it). A `Depends on` line names only a task earlier in this file or a task of Plan A. No push, PR, GitHub write or Orca write verb is authorized by this plan.
- Rebase first. This plan was written on base 0406ef5b0. origin/master is now d4d1662a8 and already holds PR #539 (sweep) and PR #548 (the D2 "claim-only" superseded note in docs/designs/issue-watcher.md). Every task below starts from a worktree based on current origin/master.
- Evidence for every factual claim is in ./artifacts/validation.md (read-only measurements, file and line citations, and what is UNVERIFIED). Real code locations are in ./artifacts/codegraph-grounding.md.
- Chosen claim-side change: B1b, the watcher claims with `--pipeline none` and the coordinator runs the existing `orca_worktree.py worktree` step, then `worker-start --worktree path:<that worktree>`. The owner confirmed it on 2026-11-14 and again on 2026-11-15 (Q35 = B1b; the first reply wrote "Q53 b1b" next to "2. Approved", read as Q35). B2, a new claim level, is not built.
- Owner answers: see Plan A Task 19.
- Owner decision Q34 (2026-11-14): the plan-writing worker runs without the launch-level guard (G1) for ONE test issue only. The written acceptance must cover the loss of the guard itself (no block on commit, push, merge, GitHub writes or /sc:implement), the owner writes that issue's text, and it is not stretched from the Decision 1 acceptance of permission checks off. Before any other issue runs through this flow, the guard is changed (G2, Tasks 13 to 15 of this file).
- Accepted earlier and carried here: only the coordinator tells the worker to proceed; one person-opened coordinator owns all watcher-claimed issues on this host with a lock per issue; nothing starts while the coordinator is down; one grant row per pipeline issue; one GitHub login on this host means an agent could apply the approval label or post the approval comment (Decision 4, accepted).
- New code goes in a new package `src/superclaude/cli/issue_pipeline/` and tests in `tests/issue_pipeline/`. The tests in tests/issue_watch/test_module_boundaries.py pin what each issue_watch module may import, and tests/issue_watch/test_no_text.py forbids a gh call that asks for comment text, so issue_pipeline imports from issue_watch and never the reverse.
- Never edit `.claude/` mirrors; edit `src/superclaude/` and run `make sync-dev`. Always stage `.dev/tasks` and the `src/` changes, never `.claude/`; commit only when the owner asks.
- The merged requirements file in the brainstorm folder is not edited by any task; Plan A Task 19 writes the change list for it inside this package.
- Every command is run with `uv run`.
Start sha: fbaf488bd19966f5cecd45ddca1e34d45455242c
Diff against the start snapshot (git diff fbaf488bd19966f5cecd45ddca1e34d45455242c f823c5e612262bedacef5e79609c05eef563a95b, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: as in the first review.
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index c430a3985..106c00aec 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -438,7 +438,9 @@ if [ "$LL_BRANCH" = tool ]; then
             # so install_hooks is looked for in T.
             LL_TT=$T
             case $T in *install_hooks*) LL_CLASSES+='TAMPER ' ;; esac
-            LL_CL=0 LL_CF=0 # a claude word; a claude launch flag word (whole command)
+            LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
+            LL_GLOB=0 # once per command: a glob character in the text
+            case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
             for seg in "${segs[@]}"; do
                 ws=($seg)
                 LL_SC=0 # a superclaude word earlier in this segment
@@ -453,12 +455,19 @@ if [ "$LL_BRANCH" = tool ]; then
                     superclaude | superclaude.*) LL_SC=1 ;;
                     ccsession* | tmux | screen | xdotool | ydotool) LL_CLASSES+='ESCAPE ' ;;
                     orca)
-                        # w1, w2: the next two non-option words; --version counts as w1.
+                        # w1, w2: the next two non-option words. G2: an option that comes before the verb
+                        # words and is followed by another word may take that word as its value, so the
+                        # verb Orca runs is unknown (w1 and w2 are "-"); the loop stops there, so its cost
+                        # does not grow with the later words. Only --version as the last word counts as w1.
                         LL_W1= LL_W2=
                         for ((j = i + 1; j < ${#ws[@]}; j++)); do
                             case ${ws[j]} in
-                            --version) [ -n "$LL_W1" ] || { LL_W1=--version && break; } ;;
-                            -*) ;;
+                            -*)
+                                if [ $((j + 1)) -lt ${#ws[@]} ]; then
+                                    case $LL_W1 in status | help) ;; *) LL_W1=- LL_W2=- && break ;; esac
+                                elif [ -z "$LL_W1" ] && [ "${ws[j]}" = --version ]; then
+                                    LL_W1=--version
+                                fi ;;
                             *)
                                 if [ -z "$LL_W1" ]; then
                                     LL_W1=${ws[j]}
@@ -469,14 +478,71 @@ if [ "$LL_BRANCH" = tool ]; then
                             esac
                         done
                         case "$LL_W1 $LL_W2" in
-                        'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read') ;;
-                        'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show') ;;
-                        *) case ${ws[${#ws[@]} - 1]} in --help | -h) ;; *) LL_CLASSES+='ESCAPE ' ;; esac ;;
+                        'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
+                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
+                            # the word view drops * ? [ {, so a glob could be an option the guard never saw
+                            [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
+                        'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops
+                        '- -') LL_CLASSES+='ESCAPE ' ;;
+                        *) case ${ws[${#ws[@]} - 1]} in
+                            --help | -h) { [ "$LL_GLOB" = 0 ] && [ $((${#ws[@]} - i)) -le 4 ]; } || LL_CLASSES+='ESCAPE ' ;; # help only on a short call: orca, two verb words, help
+                            *) LL_CLASSES+='ESCAPE ' ;;
+                            esac ;;
                         esac ;;
                     esac
                 done
             done
             [ "$LL_CL$LL_CF" = 11 ] && LL_CLASSES+='ESCAPE '
+            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker may message only its
+            # coordinator. ws is not the real argument list (quotes are gone, a quoted ; | ( starts
+            # a segment), so the raw command must be one orca send|ask call of plain words and quoted
+            # strings with no expansion, and every argument an option or an option's value.
+            if [ "$LL_SA" = 1 ]; then
+                LL_RE_TOK='([A-Za-z0-9_.:=@/+-]+|"[^"$`\\]*"|'\''[^'\'']*'\'')'
+                LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"
+                LL_RE_ARG="^ +${LL_RE_TOK}( .*|)\$"
+                LL_RE_RUN='^run:[A-Za-z0-9_-]+$'
+                LL_SBAD=1
+                # shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test.
+                if [ "${#cmd}" -le 8192 ] && [[ $cmd != *$'\n'* ]] && [[ $cmd =~ $LL_RE_CALL ]]; then
+                    LL_SBAD=0 LL_WANT= LL_K=0 LL_SREST=${BASH_REMATCH[3]}
+                    while [ "$LL_SBAD" = 0 ] && [ -n "$LL_SREST" ]; do
+                        LL_K=$((LL_K + 1))
+                        if [ "$LL_K" -gt 64 ] || ! [[ $LL_SREST =~ $LL_RE_ARG ]]; then
+                            LL_SBAD=1
+                            break
+                        fi
+                        LL_A=${BASH_REMATCH[1]} LL_SREST=${BASH_REMATCH[2]}
+                        case $LL_A in \"* | \'*) LL_A=${LL_A:1:${#LL_A}-2} ;; esac
+                        if [ "$LL_WANT" = to ]; then
+                            LL_WANT=
+                            [[ $LL_A =~ $LL_RE_RUN ]] || LL_SBAD=1
+                            continue
+                        fi
+                        if [ "$LL_WANT" = value ] && [[ $LL_A != -* ]]; then
+                            LL_WANT=
+                            continue
+                        fi
+                        LL_L=${LL_A,,} # an option name in any case is read as its lower-case form
+                        LL_WANT= LL_SN=${LL_L%%=*}
+                        case $LL_L in
+                        --to) LL_WANT=to ;;
+                        --to=*) [[ ${LL_A#*=} =~ $LL_RE_RUN ]] || LL_SBAD=1 ;;
+                        --to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;; # another run or another Orca server
+                        --?*)
+                            # a name Orca could read as --to or --run (--=, --t, --r, --ru) is ESCAPE
+                            if [[ "--to" == "$LL_SN"* || "--run" == "$LL_SN"* ]]; then
+                                LL_SBAD=1
+                            elif [ "$LL_L" = "$LL_SN" ] && [ "$LL_L" != --json ]; then
+                                LL_WANT=value
+                            fi ;;
+                        *) LL_SBAD=1 ;; # a bare word, a short -x option, or a lone --
+                        esac
+                    done
+                    [ "$LL_WANT" = to ] && LL_SBAD=1 # --to with no value
+                fi
+                [ "$LL_SBAD" = 1 ] && LL_CLASSES+='ESCAPE '
+            fi
             # Git (FR-L-28 to FR-L-34) and gh (FR-L-35 to FR-L-39): G1, G2 and
             # H2 test G; G3, G4, H1, H3, H4 and H5 read the words of each
             # segment; then the canonical push check on raw cmd.
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 3363d6f99..b02ee636a 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -17,7 +17,14 @@ from superclaude.cli.issue_watch import cycle
 from superclaude.cli.issue_watch import github as gh
 from superclaude.cli.issue_watch.runner import Runner, SubprocessRunner
 
-from . import approval_line, approval_record, plan_hash, reads, stage_predicates
+from . import (
+    approval_line,
+    approval_record,
+    plan_hash,
+    reads,
+    release,
+    stage_predicates,
+)
 
 _EXIT_REFUSED = 1
 _EXIT_CONFIG = 2
@@ -190,6 +197,23 @@ def record_mark_command(
     )
 
 
+@issue_pipeline_group.command("release-worker")
+@click.argument("session_id")
+@click.option(
+    "--store",
+    type=click.Path(path_type=Path),
+    default=None,
+    help="The launch-level store; default ~/.claude/state/launch-level.",
+)
+def release_worker_command(session_id: str, store: Path | None) -> None:
+    """Release a bound worker's session after its plan approval is recorded."""
+    try:
+        click.echo(release.release(session_id, store))
+    except release.ReleaseError as exc:
+        click.echo(f"refused:{exc.reason}")
+        raise SystemExit(_EXIT_REFUSED) from None
+
+
 # --- stage-status: read-only -------------------------------------------------
 
 
diff --git a/src/superclaude/cli/issue_pipeline/release.py b/src/superclaude/cli/issue_pipeline/release.py
new file mode 100644
index 000000000..1008f75b2
--- /dev/null
+++ b/src/superclaude/cli/issue_pipeline/release.py
@@ -0,0 +1,66 @@
+"""Release a bound worker from the launch-level guard (G2, route A).
+
+The coordinator calls this after it has recorded a plan approval. It creates the
+worker session's ``.ok`` file, the file ``launch-level-guard.sh`` already reads
+(a worktree-level session with an ``.ok`` file becomes ``worktree (approved)``),
+so no release logic is added to the guard. The worker itself cannot do this: a
+command that names the store is blocked for a bound session (LL-TAMPER).
+
+Nothing here prints file text; every result is a closed word.
+"""
+
+from __future__ import annotations
+
+import os
+import re
+from pathlib import Path
+
+_SESSION_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}")  # the guard's own rule
+_WORKTREE_RECORDS = ("worktree", "worktree\n")
+
+
+class ReleaseError(Exception):
+    """A closed refusal; ``reason`` never holds file or user text."""
+
+    def __init__(self, reason: str) -> None:
+        super().__init__(reason)
+        self.reason = reason
+
+
+def default_store() -> Path:
+    return Path.home() / ".claude" / "state" / "launch-level"
+
+
+def _real_dir(path: Path) -> bool:
+    return path.is_dir() and not path.is_symlink() and path.stat().st_uid == os.getuid()
+
+
+def release(session_id: str, store: str | Path | None = None) -> str:
+    """Create ``sessions/<session_id>.ok``; return ``released`` or ``already-released``.
+
+    Refuses (``ReleaseError``) an id the guard would not accept, a store or
+    session record that is missing, a link or not owned by this user, and a
+    session that is not at the worktree level (only that level has a release).
+    """
+    if not isinstance(session_id, str) or not _SESSION_ID.fullmatch(session_id):
+        raise ReleaseError("bad-session-id")
+    sessions = Path(store if store is not None else default_store()) / "sessions"
+    if not _real_dir(sessions):
+        raise ReleaseError("no-store")
+    record = sessions / session_id
+    if not record.is_file() or record.is_symlink():
+        raise ReleaseError("not-bound")
+    if record.read_text(encoding="utf-8", errors="replace")[:13] not in (
+        _WORKTREE_RECORDS
+    ):
+        raise ReleaseError("not-worktree-level")
+    try:
+        fd = os.open(
+            sessions / f"{session_id}.ok",
+            os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
+            0o600,
+        )
+    except FileExistsError:
+        return "already-released"
+    os.close(fd)
+    return "released"
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index c430a3985..106c00aec 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -438,7 +438,9 @@ if [ "$LL_BRANCH" = tool ]; then
             # so install_hooks is looked for in T.
             LL_TT=$T
             case $T in *install_hooks*) LL_CLASSES+='TAMPER ' ;; esac
-            LL_CL=0 LL_CF=0 # a claude word; a claude launch flag word (whole command)
+            LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
+            LL_GLOB=0 # once per command: a glob character in the text
+            case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
             for seg in "${segs[@]}"; do
                 ws=($seg)
                 LL_SC=0 # a superclaude word earlier in this segment
@@ -453,12 +455,19 @@ if [ "$LL_BRANCH" = tool ]; then
                     superclaude | superclaude.*) LL_SC=1 ;;
                     ccsession* | tmux | screen | xdotool | ydotool) LL_CLASSES+='ESCAPE ' ;;
                     orca)
-                        # w1, w2: the next two non-option words; --version counts as w1.
+                        # w1, w2: the next two non-option words. G2: an option that comes before the verb
+                        # words and is followed by another word may take that word as its value, so the
+                        # verb Orca runs is unknown (w1 and w2 are "-"); the loop stops there, so its cost
+                        # does not grow with the later words. Only --version as the last word counts as w1.
                         LL_W1= LL_W2=
                         for ((j = i + 1; j < ${#ws[@]}; j++)); do
                             case ${ws[j]} in
-                            --version) [ -n "$LL_W1" ] || { LL_W1=--version && break; } ;;
-                            -*) ;;
+                            -*)
+                                if [ $((j + 1)) -lt ${#ws[@]} ]; then
+                                    case $LL_W1 in status | help) ;; *) LL_W1=- LL_W2=- && break ;; esac
+                                elif [ -z "$LL_W1" ] && [ "${ws[j]}" = --version ]; then
+                                    LL_W1=--version
+                                fi ;;
                             *)
                                 if [ -z "$LL_W1" ]; then
                                     LL_W1=${ws[j]}
@@ -469,14 +478,71 @@ if [ "$LL_BRANCH" = tool ]; then
                             esac
                         done
                         case "$LL_W1 $LL_W2" in
-                        'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read') ;;
-                        'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show') ;;
-                        *) case ${ws[${#ws[@]} - 1]} in --help | -h) ;; *) LL_CLASSES+='ESCAPE ' ;; esac ;;
+                        'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
+                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
+                            # the word view drops * ? [ {, so a glob could be an option the guard never saw
+                            [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
+                        'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops
+                        '- -') LL_CLASSES+='ESCAPE ' ;;
+                        *) case ${ws[${#ws[@]} - 1]} in
+                            --help | -h) { [ "$LL_GLOB" = 0 ] && [ $((${#ws[@]} - i)) -le 4 ]; } || LL_CLASSES+='ESCAPE ' ;; # help only on a short call: orca, two verb words, help
+                            *) LL_CLASSES+='ESCAPE ' ;;
+                            esac ;;
                         esac ;;
                     esac
                 done
             done
             [ "$LL_CL$LL_CF" = 11 ] && LL_CLASSES+='ESCAPE '
+            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker may message only its
+            # coordinator. ws is not the real argument list (quotes are gone, a quoted ; | ( starts
+            # a segment), so the raw command must be one orca send|ask call of plain words and quoted
+            # strings with no expansion, and every argument an option or an option's value.
+            if [ "$LL_SA" = 1 ]; then
+                LL_RE_TOK='([A-Za-z0-9_.:=@/+-]+|"[^"$`\\]*"|'\''[^'\'']*'\'')'
+                LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"
+                LL_RE_ARG="^ +${LL_RE_TOK}( .*|)\$"
+                LL_RE_RUN='^run:[A-Za-z0-9_-]+$'
+                LL_SBAD=1
+                # shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test.
+                if [ "${#cmd}" -le 8192 ] && [[ $cmd != *$'\n'* ]] && [[ $cmd =~ $LL_RE_CALL ]]; then
+                    LL_SBAD=0 LL_WANT= LL_K=0 LL_SREST=${BASH_REMATCH[3]}
+                    while [ "$LL_SBAD" = 0 ] && [ -n "$LL_SREST" ]; do
+                        LL_K=$((LL_K + 1))
+                        if [ "$LL_K" -gt 64 ] || ! [[ $LL_SREST =~ $LL_RE_ARG ]]; then
+                            LL_SBAD=1
+                            break
+                        fi
+                        LL_A=${BASH_REMATCH[1]} LL_SREST=${BASH_REMATCH[2]}
+                        case $LL_A in \"* | \'*) LL_A=${LL_A:1:${#LL_A}-2} ;; esac
+                        if [ "$LL_WANT" = to ]; then
+                            LL_WANT=
+                            [[ $LL_A =~ $LL_RE_RUN ]] || LL_SBAD=1
+                            continue
+                        fi
+                        if [ "$LL_WANT" = value ] && [[ $LL_A != -* ]]; then
+                            LL_WANT=
+                            continue
+                        fi
+                        LL_L=${LL_A,,} # an option name in any case is read as its lower-case form
+                        LL_WANT= LL_SN=${LL_L%%=*}
+                        case $LL_L in
+                        --to) LL_WANT=to ;;
+                        --to=*) [[ ${LL_A#*=} =~ $LL_RE_RUN ]] || LL_SBAD=1 ;;
+                        --to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;; # another run or another Orca server
+                        --?*)
+                            # a name Orca could read as --to or --run (--=, --t, --r, --ru) is ESCAPE
+                            if [[ "--to" == "$LL_SN"* || "--run" == "$LL_SN"* ]]; then
+                                LL_SBAD=1
+                            elif [ "$LL_L" = "$LL_SN" ] && [ "$LL_L" != --json ]; then
+                                LL_WANT=value
+                            fi ;;
+                        *) LL_SBAD=1 ;; # a bare word, a short -x option, or a lone --
+                        esac
+                    done
+                    [ "$LL_WANT" = to ] && LL_SBAD=1 # --to with no value
+                fi
+                [ "$LL_SBAD" = 1 ] && LL_CLASSES+='ESCAPE '
+            fi
             # Git (FR-L-28 to FR-L-34) and gh (FR-L-35 to FR-L-39): G1, G2 and
             # H2 test G; G3, G4, H1, H3, H4 and H5 read the words of each
             # segment; then the canonical push check on raw cmd.
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
new file mode 100644
index 000000000..387fe361f
--- /dev/null
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -0,0 +1,260 @@
+"""A bound plan-writing worker can ask and be released (Plan B Task 14, design G2).
+
+The worker is bound the way the guard binds any session: a first prompt that
+holds ``[sc-launch:v1:<32 hex>]`` and a matching ``pending/<nonce>`` record the
+test writes, never a ``sessions/<id>`` file written by hand. The release is the
+coordinator-side ``release`` helper, which creates the session's ``.ok`` file.
+"""
+
+from __future__ import annotations
+
+import time
+
+import pytest
+
+from superclaude.cli.issue_pipeline import release
+from tests.hooks.test_launch_level_guard import (
+    NONCE,
+    SID,
+    _assert_bound,
+    _assert_decision,
+    _bash,
+    _marker,
+    _pending,
+    _prompt,
+    _run,
+    _skill,
+    _store,
+)
+
+HEARTBEAT = (
+    "orca orchestration send --from term_1d62 --type heartbeat --subject alive"
+    " --task-id task_9b94 --dispatch-id ctx_e194 --phase implementing"
+)
+ASK = (
+    "orca orchestration ask --from term_1d62 --question plan-ready --timeout-ms 600000"
+)
+
+
+def _bind_worker(tmp_path) -> None:
+    _pending(tmp_path, "worktree", NONCE)
+    result = _run(_prompt(_marker() + " write the plan for issue 9"), tmp_path)
+    assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
+    _assert_bound(tmp_path, SID, "worktree")
+
+
+def _allowed(result) -> bool:
+    return (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
+
+
+def test_a_prompt_with_the_marker_binds_the_worker_and_one_without_does_not(tmp_path):
+    _bind_worker(tmp_path)
+    other = tmp_path / "other"
+    other.mkdir()
+    assert _allowed(_run(_prompt("write the plan for issue 9"), other))
+    assert not (_store(other / "home") / "sessions" / SID).exists()
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        HEARTBEAT,
+        ASK,
+        HEARTBEAT + " --to run:run_93bf",
+        ASK + " --to run:run_93bf",
+        HEARTBEAT + ' --body "the plan is ready for approval"',
+        HEARTBEAT + ' --phase "<short: investigating|implementing|reviewing|waiting>"',
+        "orca orchestration ask --from term_1d62 --question 'may I proceed? (yes or no)'",
+        "orca orchestration send --type worker_done --subject done --outcome succeeded",
+        HEARTBEAT + ' --body "ready; please approve (issue 9) & reply"',
+        HEARTBEAT + ' --to "run:run_93bf"',
+        ASK + " --to=run:run_93bf",
+        HEARTBEAT + " --body 'do not use --to dispatch:x'",
+        HEARTBEAT + " --json",
+        "/usr/local/bin/" + HEARTBEAT,
+    ],
+)
+def test_a_bound_worker_may_send_and_ask_its_coordinator(tmp_path, command):
+    _bind_worker(tmp_path)
+    assert _allowed(_run(_bash(command), tmp_path))
+
+
+def test_the_address_check_ends_well_inside_the_hook_time_limit(tmp_path):
+    _bind_worker(tmp_path)
+    command = "orca orchestration send " + "--a b " * 1300
+    started = time.monotonic()
+    result = _run(_bash(command), tmp_path)
+    assert time.monotonic() - started < 5
+    _assert_decision(result, tmp_path, "LL-ESCAPE", "W", text=True)
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "git push origin x; " + "orca " * 12000,
+        "git push origin x; " + "orca -x " * 4000,
+        "git push origin x; " + "orca status " * 5000,
+        "git push origin x; " + "orca worktree list " * 3000,
+    ],
+)
+def test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit(
+    tmp_path, command
+):
+    _bind_worker(tmp_path)
+    started = time.monotonic()
+    result = _run(_bash(command), tmp_path)
+    assert time.monotonic() - started < 3
+    assert result.returncode == 2
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        HEARTBEAT + " --to dispatch:ctx_other",
+        HEARTBEAT + ' --to "@all"',
+        HEARTBEAT + " --to @idle",
+        HEARTBEAT + " --to @worktree:abc",
+        HEARTBEAT + " --to term_other",
+        HEARTBEAT + " --to=dispatch:ctx_other",
+        HEARTBEAT + " --to run:run_93bf --to dispatch:ctx_other",
+        HEARTBEAT + " --to",
+        HEARTBEAT + " --run run_other",
+        ASK + " --to dispatch:ctx_other",
+        ASK + " --run=run_other",
+        # a shell expansion that puts a --to on the real command line unseen
+        HEARTBEAT + " --{to=dispatch:ctx_o,}",
+        HEARTBEAT + " --t{o=dispatch:ctx_o,}",
+        HEARTBEAT + " -{-to=dispatch:ctx_o,}",
+        "X=to; " + HEARTBEAT + " --$X dispatch:ctx_o",
+        "X=to; " + HEARTBEAT + " --${X} dispatch:ctx_o",
+        HEARTBEAT + " --to run:r1 `echo --to dispatch:x`",
+        HEARTBEAT + " --to run:r1 $(echo --to dispatch:x)",
+        ASK + " --{to=dispatch:ctx_o,}",
+        # a line continuation or a glob hides the --to from the word view
+        HEARTBEAT + " \\\n--to dispatch:ctx_o",
+        "orca orchestration send \\\n--to dispatch:ctx_o --type heartbeat",
+        HEARTBEAT + " --t*",
+        HEARTBEAT + " --t[o]",
+        HEARTBEAT + " --t?",
+        HEARTBEAT + " *",
+        HEARTBEAT + ' --body "$HOME"',
+        HEARTBEAT + " --body hi\n--to dispatch:ctx_o",
+        "echo hi; " + HEARTBEAT,
+        HEARTBEAT + " | cat",
+        HEARTBEAT + " --body 'it'\"'\"'s' --to=@all",
+        # a quoted ; | ( starts a new segment in the word view; the raw command does not
+        HEARTBEAT + ' --phase "a|b" --to dispatch:ctx_o',
+        ASK + " --question '(x)' --to dispatch:ctx_o",
+        HEARTBEAT + ' --body "x; y" --to @all',
+        HEARTBEAT + ' --to "run:r1,dispatch:ctx_o"',
+        HEARTBEAT + ' "--to" "@all"',
+        HEARTBEAT + " --body 'two\nlines'",
+        # spellings Orca might read as --to or --run, bare words and other shapes
+        HEARTBEAT + " --t dispatch:ctx_o",
+        HEARTBEAT + " --=dispatch:ctx_o",
+        HEARTBEAT + " -t dispatch:ctx_o",
+        HEARTBEAT + " -- --to dispatch:ctx_o",
+        ASK + " --ru run_other",
+        HEARTBEAT + " --json dispatch:ctx_o",
+        "orca orchestration send x",
+        "X=1 " + HEARTBEAT,
+        "env " + HEARTBEAT,
+        HEARTBEAT + " --body " + "a" * 9000,
+        # an option name in another case
+        HEARTBEAT + " --To dispatch:ctx_o",
+        HEARTBEAT + " --TO=dispatch:ctx_o",
+        ASK + " --RUN run_other",
+        # another Orca server is not the worker's own coordinator
+        HEARTBEAT + " --environment other",
+        ASK + " --pairing-code abc123",
+        # an option before the verb words may take the next word as its value
+        "orca --foo status orchestration send --to dispatch:ctx_o",
+        "orca --foo status orchestration send --to @all",
+        "orca --json orchestration send --to dispatch:ctx_o",
+        "orca --version orchestration send --to dispatch:ctx_o",
+        "orca *status orchestration send --to dispatch:ctx_o",
+        "orca ?tatus orchestration ask --to @all",
+    ],
+)
+def test_a_bound_worker_cannot_address_another_worker_or_a_group(tmp_path, command):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
+    )
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "orca orchestration dispatch x",
+        "orca orchestration reply --id msg_x --body hi",
+        "orca terminal send --text approved",
+        "orca worktree create --name x",
+        "orca agent launch --name w",
+        # the same verbs behind an option, a flag value or a glob
+        "orca --foo status orchestration dispatch x",
+        "orca --foo status worktree create --name x",
+        "orca --foo worktree list worktree create",
+        "orca orchestration dispatch x --note --help",
+        "orca * --help",
+        "orca worktree list *",
+        "orca * status orchestration send --to dispatch:ctx_o",
+        "orca agent launch --name w --help",
+    ],
+)
+def test_every_other_orca_word_stays_blocked_for_a_bound_worker(tmp_path, command):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
+    )
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "orca status",
+        "orca --version",
+        "orca worktree list",
+        "orca list --help",
+        "orca agent launch -h",
+    ],
+)
+def test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker(tmp_path, command):
+    _bind_worker(tmp_path)
+    assert _allowed(_run(_bash(command), tmp_path))
+
+
+@pytest.mark.parametrize(
+    ("command", "msg_id"),
+    [
+        ("git push -u origin feature", "LL-PUSH"),
+        ("gh pr create --repo IronbellyOrg/IronClaude --title x", "LL-SUBMIT"),
+        ("git commit -m x", "LL-COMMIT"),
+    ],
+)
+def test_a_bound_worker_is_still_blocked_from_publishing(tmp_path, command, msg_id):
+    _bind_worker(tmp_path)
+    assert _allowed(_run(_bash(HEARTBEAT), tmp_path))
+    _assert_decision(_run(_bash(command), tmp_path), tmp_path, msg_id, "W", text=True)
+
+
+def test_bound_send_ask_implement_blocked_release_implement_allowed(tmp_path):
+    _bind_worker(tmp_path)
+    assert _allowed(_run(_bash(HEARTBEAT), tmp_path))
+    assert _allowed(_run(_bash(ASK), tmp_path))
+    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
+    store = _store(tmp_path / "home")
+    assert release.release(SID, store) == "released"
+    assert _allowed(_run(_skill("sc:implement"), tmp_path))
+    assert _allowed(_run(_bash(HEARTBEAT), tmp_path))
+
+
+def test_a_forged_release_from_the_workers_own_session_is_blocked_as_tampering(
+    tmp_path,
+):
+    _bind_worker(tmp_path)
+    forged = f"touch ~/.claude/state/launch-level/sessions/{SID}.ok"
+    _assert_decision(
+        _run(_bash(forged), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
+    )
+    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
diff --git a/tests/issue_pipeline/test_release.py b/tests/issue_pipeline/test_release.py
new file mode 100644
index 000000000..af292ba51
--- /dev/null
+++ b/tests/issue_pipeline/test_release.py
@@ -0,0 +1,89 @@
+"""The coordinator-side release of a bound worker (Plan B Task 14, design G2 route A)."""
+
+from __future__ import annotations
+
+import stat
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline import release
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+
+SID = "sess-abc_123"
+
+
+def _store(tmp_path, record: str | None = "worktree"):
+    store = tmp_path / "store"
+    sessions = store / "sessions"
+    sessions.mkdir(parents=True)
+    if record is not None:
+        (sessions / SID).write_text(record)
+    return store
+
+
+def test_release_creates_one_empty_private_ok_file(tmp_path):
+    store = _store(tmp_path)
+    assert release.release(SID, store) == "released"
+    ok = store / "sessions" / f"{SID}.ok"
+    assert ok.read_bytes() == b""
+    assert stat.S_IMODE(ok.stat().st_mode) == 0o600
+
+
+def test_a_second_release_changes_nothing(tmp_path):
+    store = _store(tmp_path)
+    release.release(SID, store)
+    assert release.release(SID, store) == "already-released"
+
+
+@pytest.mark.parametrize("sid", ["", "../x", "a/b", "-x", "a b", "x" * 129, "ok\n"])
+def test_an_id_the_guard_would_not_accept_is_refused(tmp_path, sid):
+    with pytest.raises(release.ReleaseError) as err:
+        release.release(sid, _store(tmp_path))
+    assert err.value.reason == "bad-session-id"
+
+
+def test_an_unbound_session_is_refused(tmp_path):
+    with pytest.raises(release.ReleaseError) as err:
+        release.release(SID, _store(tmp_path, record=None))
+    assert err.value.reason == "not-bound"
+
+
+@pytest.mark.parametrize("record", ["full", "full-submit", "degraded", ""])
+def test_only_a_worktree_level_session_has_a_release(tmp_path, record):
+    store = _store(tmp_path, record)
+    with pytest.raises(release.ReleaseError) as err:
+        release.release(SID, store)
+    assert err.value.reason == "not-worktree-level"
+    assert not (store / "sessions" / f"{SID}.ok").exists()
+
+
+def test_a_missing_store_or_a_linked_record_or_directory_is_refused(tmp_path):
+    with pytest.raises(release.ReleaseError) as err:
+        release.release(SID, tmp_path / "none")
+    assert err.value.reason == "no-store"
+    store = _store(tmp_path, record=None)
+    real = tmp_path / "real"
+    real.write_text("worktree")
+    (store / "sessions" / SID).symlink_to(real)
+    with pytest.raises(release.ReleaseError) as err:
+        release.release(SID, store)
+    assert err.value.reason == "not-bound"
+    linked = tmp_path / "linked"
+    linked.mkdir()
+    (linked / "sessions").symlink_to(store / "sessions")
+    with pytest.raises(release.ReleaseError) as err:
+        release.release(SID, linked)
+    assert err.value.reason == "no-store"
+
+
+def test_the_cli_verb_prints_closed_words_only(tmp_path):
+    store = _store(tmp_path)
+    run = CliRunner().invoke(
+        issue_pipeline_group, ["release-worker", SID, "--store", str(store)]
+    )
+    assert (run.exit_code, run.output) == (0, "released\n")
+    run = CliRunner().invoke(
+        issue_pipeline_group, ["release-worker", "../x", "--store", str(store)]
+    )
+    assert (run.exit_code, run.output) == (1, "refused:bad-session-id\n")
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index 3fdcc007c..106c00aec 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -439,6 +439,8 @@ if [ "$LL_BRANCH" = tool ]; then
             LL_TT=$T
             case $T in *install_hooks*) LL_CLASSES+='TAMPER ' ;; esac
             LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
+            LL_GLOB=0 # once per command: a glob character in the text
+            case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
             for seg in "${segs[@]}"; do
                 ws=($seg)
                 LL_SC=0 # a superclaude word earlier in this segment
@@ -453,20 +455,39 @@ if [ "$LL_BRANCH" = tool ]; then
                     superclaude | superclaude.*) LL_SC=1 ;;
                     ccsession* | tmux | screen | xdotool | ydotool) LL_CLASSES+='ESCAPE ' ;;
                     orca)
-                        # G2: w1, w2 are the two words right after orca. No option is skipped: a flag
-                        # may take the next word as its value, so the verb Orca runs would be unknown.
-                        LL_W1=${ws[i + 1]-} LL_W2=${ws[i + 2]-} LL_OPT=0 LL_GLOB=0
-                        for ((j = i + 1; j < ${#ws[@]} - 1; j++)); do
-                            case ${ws[j]} in -*) LL_OPT=1 ;; esac
+                        # w1, w2: the next two non-option words. G2: an option that comes before the verb
+                        # words and is followed by another word may take that word as its value, so the
+                        # verb Orca runs is unknown (w1 and w2 are "-"); the loop stops there, so its cost
+                        # does not grow with the later words. Only --version as the last word counts as w1.
+                        LL_W1= LL_W2=
+                        for ((j = i + 1; j < ${#ws[@]}; j++)); do
+                            case ${ws[j]} in
+                            -*)
+                                if [ $((j + 1)) -lt ${#ws[@]} ]; then
+                                    case $LL_W1 in status | help) ;; *) LL_W1=- LL_W2=- && break ;; esac
+                                elif [ -z "$LL_W1" ] && [ "${ws[j]}" = --version ]; then
+                                    LL_W1=--version
+                                fi ;;
+                            *)
+                                if [ -z "$LL_W1" ]; then
+                                    LL_W1=${ws[j]}
+                                else
+                                    LL_W2=${ws[j]}
+                                    break
+                                fi ;;
+                            esac
                         done
-                        # the word view drops * ? [ {, so a glob could turn into an option the guard never saw
-                        case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
                         case "$LL_W1 $LL_W2" in
-                        '--version ' | 'status '* | 'help '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
+                        'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
                             'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
+                            # the word view drops * ? [ {, so a glob could be an option the guard never saw
                             [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
                         'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops
-                        *) case ${ws[${#ws[@]} - 1]} in --help | -h) [ "$LL_OPT$LL_GLOB" = 00 ] || LL_CLASSES+='ESCAPE ' ;; *) LL_CLASSES+='ESCAPE ' ;; esac ;;
+                        '- -') LL_CLASSES+='ESCAPE ' ;;
+                        *) case ${ws[${#ws[@]} - 1]} in
+                            --help | -h) { [ "$LL_GLOB" = 0 ] && [ $((${#ws[@]} - i)) -le 4 ]; } || LL_CLASSES+='ESCAPE ' ;; # help only on a short call: orca, two verb words, help
+                            *) LL_CLASSES+='ESCAPE ' ;;
+                            esac ;;
                         esac ;;
                     esac
                 done
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 3fdcc007c..106c00aec 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -439,6 +439,8 @@ if [ "$LL_BRANCH" = tool ]; then
             LL_TT=$T
             case $T in *install_hooks*) LL_CLASSES+='TAMPER ' ;; esac
             LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
+            LL_GLOB=0 # once per command: a glob character in the text
+            case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
             for seg in "${segs[@]}"; do
                 ws=($seg)
                 LL_SC=0 # a superclaude word earlier in this segment
@@ -453,20 +455,39 @@ if [ "$LL_BRANCH" = tool ]; then
                     superclaude | superclaude.*) LL_SC=1 ;;
                     ccsession* | tmux | screen | xdotool | ydotool) LL_CLASSES+='ESCAPE ' ;;
                     orca)
-                        # G2: w1, w2 are the two words right after orca. No option is skipped: a flag
-                        # may take the next word as its value, so the verb Orca runs would be unknown.
-                        LL_W1=${ws[i + 1]-} LL_W2=${ws[i + 2]-} LL_OPT=0 LL_GLOB=0
-                        for ((j = i + 1; j < ${#ws[@]} - 1; j++)); do
-                            case ${ws[j]} in -*) LL_OPT=1 ;; esac
+                        # w1, w2: the next two non-option words. G2: an option that comes before the verb
+                        # words and is followed by another word may take that word as its value, so the
+                        # verb Orca runs is unknown (w1 and w2 are "-"); the loop stops there, so its cost
+                        # does not grow with the later words. Only --version as the last word counts as w1.
+                        LL_W1= LL_W2=
+                        for ((j = i + 1; j < ${#ws[@]}; j++)); do
+                            case ${ws[j]} in
+                            -*)
+                                if [ $((j + 1)) -lt ${#ws[@]} ]; then
+                                    case $LL_W1 in status | help) ;; *) LL_W1=- LL_W2=- && break ;; esac
+                                elif [ -z "$LL_W1" ] && [ "${ws[j]}" = --version ]; then
+                                    LL_W1=--version
+                                fi ;;
+                            *)
+                                if [ -z "$LL_W1" ]; then
+                                    LL_W1=${ws[j]}
+                                else
+                                    LL_W2=${ws[j]}
+                                    break
+                                fi ;;
+                            esac
                         done
-                        # the word view drops * ? [ {, so a glob could turn into an option the guard never saw
-                        case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
                         case "$LL_W1 $LL_W2" in
-                        '--version ' | 'status '* | 'help '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
+                        'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
                             'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
+                            # the word view drops * ? [ {, so a glob could be an option the guard never saw
                             [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
                         'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops
-                        *) case ${ws[${#ws[@]} - 1]} in --help | -h) [ "$LL_OPT$LL_GLOB" = 00 ] || LL_CLASSES+='ESCAPE ' ;; *) LL_CLASSES+='ESCAPE ' ;; esac ;;
+                        '- -') LL_CLASSES+='ESCAPE ' ;;
+                        *) case ${ws[${#ws[@]} - 1]} in
+                            --help | -h) { [ "$LL_GLOB" = 0 ] && [ $((${#ws[@]} - i)) -le 4 ]; } || LL_CLASSES+='ESCAPE ' ;; # help only on a short call: orca, two verb words, help
+                            *) LL_CLASSES+='ESCAPE ' ;;
+                            esac ;;
                         esac ;;
                     esac
                 done
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 7d7e7725b..387fe361f 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -88,6 +88,25 @@ def test_the_address_check_ends_well_inside_the_hook_time_limit(tmp_path):
     _assert_decision(result, tmp_path, "LL-ESCAPE", "W", text=True)
 
 
+@pytest.mark.parametrize(
+    "command",
+    [
+        "git push origin x; " + "orca " * 12000,
+        "git push origin x; " + "orca -x " * 4000,
+        "git push origin x; " + "orca status " * 5000,
+        "git push origin x; " + "orca worktree list " * 3000,
+    ],
+)
+def test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit(
+    tmp_path, command
+):
+    _bind_worker(tmp_path)
+    started = time.monotonic()
+    result = _run(_bash(command), tmp_path)
+    assert time.monotonic() - started < 3
+    assert result.returncode == 2
+
+
 @pytest.mark.parametrize(
     "command",
     [
@@ -179,6 +198,8 @@ def test_a_bound_worker_cannot_address_another_worker_or_a_group(tmp_path, comma
         "orca orchestration dispatch x --note --help",
         "orca * --help",
         "orca worktree list *",
+        "orca * status orchestration send --to dispatch:ctx_o",
+        "orca agent launch --name w --help",
     ],
 )
 def test_every_other_orca_word_stays_blocked_for_a_bound_worker(tmp_path, command):
Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=T14.AC3 at=src/superclaude/hooks/scripts/launch-level-guard.sh:479-482 anchor="a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked" chk=y,n,n,n family=address-rule-word-forms fix=ESCAPE on expansions
F2.1 ac=T14.AC3 at=src/superclaude/hooks/scripts/launch-level-guard.sh:433-434 anchor="a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked" chk=y,n,n,n family=address-rule-word-forms fix=require the raw command to be one line of plain words and quoted strings: a backslash-newline continuation hides the --to from the word view
F2.2 ac=T14.AC3 at=src/superclaude/hooks/scripts/launch-level-guard.sh:432 anchor="a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked" chk=y,n,n,n family=address-rule-word-forms fix=require the raw command to be one line of plain words and quoted strings: a glob such as --t* expands to a --to file name and the guard sees --t
F3.1 ac=T14.AC3 at=src/superclaude/hooks/scripts/launch-level-guard.sh:455-476 anchor="a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked" chk=y,n,n,n family=orca-verb-parse fix=do not take the verb from the first two non-dash words when a flag may consume the next word; treat the call as send/ask or ESCAPE unless the raw command is the plain orca verb form: the word loop skips every dash word and takes the first two remaining words as verb and subverb, so orca --foo status orchestration send --to dispatch:x is read as status and allowed; orca --foo status orchestration dispatch x and orca --foo status worktree create were also allowed
F4.1 ac=T14.AC2 at=src/superclaude/hooks/scripts/launch-level-guard.sh:459-461 anchor="is still blocked from `git push`, `gh pr create`, `/sc:implement` and every other orca verb" chk=y,n,n,n family=guard-runtime-bound fix=take the verb words without a per-orca-word pass over all later words; compute the glob and option flags once: the new for loop over all later words runs for every orca word, so a command with many orca words costs quadratic time (0.04 s old, 3.96 s at 8 KB, over 10 s at N=3000) and can outlast the 5 s hook limit, letting a git push run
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
