pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 14: Change the guard so a bound worker can ask and be released

Acceptance criteria:
- T14.AC1: The hook tests create the bound worker through the marker path (a prompt holding the marker and a pending record), and one test runs the whole chain on that worker: bound, `orchestration send` and `ask` allowed, `/sc:implement` blocked, release, `/sc:implement` allowed.
- T14.AC2: A bound worker session in the hook tests can run `orchestration send` and `ask` to the coordinator address chosen in Task 13 and is still blocked from `git push`, `gh pr create`, `/sc:implement` and every other orca verb.
- T14.AC3: Negative test (when Task 13 chose the coordinator-only address rule): a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked; when Task 13 instead recorded the residual risk, a test pins that sentence in the design note.
- T14.AC4: After the release step the worker can run `/sc:implement`; before it, it cannot; a forged release from the worker's own session is blocked as tampering (LL-TAMPER).
- T14.AC5: `uv run pytest tests/hooks/ -k launch_level -v` passes with all existing cases unchanged, including the byte-identity test of the plugin copy.

Steps:
1. In /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/scripts/launch-level-guard.sh, replace the body of the `'orchestration send' | 'orchestration ask')` arm with only `LL_SA=1 ;;` and delete the LL_RE_SIMPLE line and the `ws` loop. Add `LL_SA=0` to the line that sets `LL_CL=0 LL_CF=0`.
2. Directly after `[ "$LL_CL$LL_CF" = 11 ] && LL_CLASSES+='ESCAPE '`, outside the normalise block, add:
```bash
            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker may message only its
            # coordinator. ws is not the real argument list (quotes are gone, a quoted ; | ( starts
            # a segment), so the raw command must be one orca send|ask call of plain words and quoted
            # strings with no expansion, and every argument an option or an option's value.
            if [ "$LL_SA" = 1 ]; then
                LL_RE_TOK='([A-Za-z0-9_.:=@/+-]+|"[^"$`\\]*"|'\''[^'\'']*'\'')'
                LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"
                LL_RE_ARG="^ +${LL_RE_TOK}( .*|)\$"
                LL_RE_RUN='^run:[A-Za-z0-9_-]+$'
                LL_BAD=1
                # shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test.
                if [ "${#cmd}" -le 8192 ] && [[ $cmd != *$'\n'* ]] && [[ $cmd =~ $LL_RE_CALL ]]; then
                    LL_BAD=0 LL_WANT= LL_K=0 LL_REST=${BASH_REMATCH[3]}
                    while [ "$LL_BAD" = 0 ] && [ -n "$LL_REST" ]; do
                        LL_K=$((LL_K + 1))
                        if [ "$LL_K" -gt 64 ] || ! [[ $LL_REST =~ $LL_RE_ARG ]]; then LL_BAD=1; break; fi
                        LL_A=${BASH_REMATCH[1]} LL_REST=${BASH_REMATCH[2]}
                        case $LL_A in \"* | \'*) LL_A=${LL_A:1:${#LL_A}-2} ;; esac
                        if [ "$LL_WANT" = to ]; then LL_WANT=; [[ $LL_A =~ $LL_RE_RUN ]] || LL_BAD=1; continue; fi
                        if [ "$LL_WANT" = value ] && [[ $LL_A != -* ]]; then LL_WANT=; continue; fi
                        LL_WANT= LL_N=${LL_A%%=*}
                        case $LL_A in
                        --to) LL_WANT=to ;;
                        --to=*) [[ ${LL_A#--to=} =~ $LL_RE_RUN ]] || LL_BAD=1 ;;
                        --to* | --run*) LL_BAD=1 ;;
                        --?*)
                            # a name Orca could read as --to or --run (--=, --t, --r, --ru) is ESCAPE
                            if [[ "--to" == "$LL_N"* || "--run" == "$LL_N"* ]]; then LL_BAD=1
                            elif [ "$LL_A" = "$LL_N" ] && [ "$LL_A" != --json ]; then LL_WANT=value; fi ;;
                        *) LL_BAD=1 ;; # a bare word, a short -x option, or a lone --
                        esac
                    done
                    [ "$LL_WANT" = to ] && LL_BAD=1 # --to with no value
                fi
                [ "$LL_BAD" = 1 ] && LL_CLASSES+='ESCAPE '
            fi
```
3. Keep the limits on length and argument count. The hook is stopped after 5 seconds (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/hooks.json:67-68), and a stopped hook does not block the call.
4. Copy the source guard byte for byte to /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/plugins/superclaude/hooks/scripts/launch-level-guard.sh.
5. In /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard.py, restore the base line `"orca orchestration send x",`, which undoes /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:183-184. `git diff` on this file must then be empty. The case expects ESCAPE, and the new rule gives ESCAPE because `x` is a bare word.
6. In /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard_worker.py, keep every existing case and add:
   - Blocked, each expecting LL-ESCAPE:
     - `HEARTBEAT + ' --phase "a|b" --to dispatch:ctx_o'`
     - `ASK + " --question '(x)' --to dispatch:ctx_o"`
     - `HEARTBEAT + ' --body "x; y" --to @all'`
     - `HEARTBEAT + ' --to "run:r1,dispatch:ctx_o"'`
     - `HEARTBEAT + ' "--to" "@all"'`
     - `HEARTBEAT + " --body 'two\nlines'"`
     - `HEARTBEAT + " --t dispatch:ctx_o"`
     - `HEARTBEAT + " --=dispatch:ctx_o"`
     - `HEARTBEAT + " -t dispatch:ctx_o"`
     - `HEARTBEAT + " -- --to dispatch:ctx_o"`
     - `ASK + " --ru run_other"`
     - `HEARTBEAT + " --json dispatch:ctx_o"`
     - `"orca orchestration send x"`
     - `"X=1 " + HEARTBEAT`
     - `"env " + HEARTBEAT`
     - `HEARTBEAT + " --body " + "a" * 9000`
   - Allowed:
     - `HEARTBEAT + ' --body "ready; please approve (issue 9) & reply"'`
     - `HEARTBEAT + ' --to "run:run_93bf"'`
     - `ASK + " --to=run:run_93bf"`
     - `HEARTBEAT + " --body 'do not use --to dispatch:x'"`
     - `HEARTBEAT + " --json"`
     - `"/usr/local/bin/" + HEARTBEAT`
   - Timing: `"orca orchestration send " + "--a b " * 1300` must be LL-ESCAPE and take under 5 seconds (measure with `time.monotonic()`).
7. Run `uv run pytest tests/hooks/ -k launch_level -v` and `uv run pytest tests/issue_pipeline/test_release.py -v`, then `make sync-dev`. Stage only `src/`, `plugins/`, `tests/` and `.dev/tasks`, never `.claude/`.
8. Not checked (Read only, no shell): the step 2 block and the bypasses in the T14.AC3 row come from reading, not a run; the step 6 cases are the check. Orca's full option list for `send` is unknown, and the address forms are taken from /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/issue-pipeline-guard-g2.md:30. Unknown options are allowed, `--json` is the only option treated as taking no value, and a send option without a value followed by a bare recipient word would pass. The 8192-byte limit blocks an unusually long `--body`. Still open, as it was before this task for every orca verb: a command that never shows the word `orca` to the guard, such as `$O orchestration send`.

differs-by: The address rule runs once per command, after the per-segment word loops. It reads the arguments split from the raw command, which must be exactly one `[path/]orca orchestration send|ask` call, and every argument must be an option or an option's value. A bare word, a short `-x` option, `--`, or an option name that is a prefix of `--to` or `--run` is ESCAPE. Both attempts decided from the normalised words `ws` and let bare words through.
