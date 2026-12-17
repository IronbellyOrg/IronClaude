model: claude-opus-5-5 family: claude rung: top (critique adviser)
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed. Review 2 marks only T14.AC3 unmet (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-2.md:3). The test worker is bound through the marker and a pending record (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:230-234). The chain test is /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:342-350. | Keep `_bind_worker` and the chain test as they are. HEARTBEAT and ASK (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:221-227) are made only of option and value pairs, so they still pass the new rule. |
| T14.AC2 | Not missed (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-2.md:3). The allowed sends and asks are /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:249-264. Every other orca verb stays blocked (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:311-325), and so do push, PR and commit (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:328-339). The default arm is untouched (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:172). | Keep these tests. All 8 allowed commands (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:252-259) are option and value pairs, plain or quoted with no `$`, backtick or backslash, so they still pass. Add the allowed cases of step 6. |
| T14.AC3 | Both attempts decide `--to` from `ws`, the guard's normalised words (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:165-171). Those are not the arguments Orca receives: review 2 shows a line continuation and a glob hiding a `--to` (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-2.md:4-5). The unreviewed LL_RE_SIMPLE gate (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:162-164) only checks the command's shape. It does not require the command to be one orca send or ask call, and it still decides from `ws`. The gate lets `|` or `(` through inside quotes (allowed cases at /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:257-258). In the normalised view those characters start a new segment (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/sc-issue-launch-level-hook.md:135), so in `--phase "a|b" --to dispatch:x` the `--to` lands in a segment the loop never reads. `--to "run:r1,dispatch:x"` is checked as the single word `run:r1` (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:167). Neither attempt dealt with spellings Orca might also read as `--to`: `--t`, `--=`, or a short `-x` option. | Steps 1-4. Check the whole raw command once: it must be exactly one `orca orchestration send|ask` call. Then split it into its real arguments and require every argument to be an option or an option's value. `--to` may only be `run:<id>` (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/issue-pipeline-guard-g2.md:32). Anything else is ESCAPE. |
| T14.AC4 | Not missed (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-2.md:3). The release helper is /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:117-145. The forged release blocked as LL-TAMPER is tested at /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:353-361. | No change to release.py, the cli.py `release-worker` verb, test_release.py or these tests. |
| T14.AC5 | The attempt changed an existing case from `"orca orchestration send x"` to `--to dispatch:x` (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:183-184). Its rule let a send with no `--to` through, so the original case would have failed. The extras run covered only three test files (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/extras-2.log:9-16), not the AC command over all of tests/hooks. | Under the new rule, `x` in `orca orchestration send x` is a bare word that is no option's value, so it is ESCAPE and the original case passes as written. tests/hooks/test_launch_level_guard.py goes back to its base text, `"orca orchestration send x",`, and ends with no diff. Copy the guard byte for byte to the plugin copy and run the exact AC command. |

differs-by: The address rule runs once per command, after the per-segment word loops. It reads the arguments split from the raw command, which must be exactly one `[path/]orca orchestration send|ask` call, and every argument must be an option or an option's value. A bare word, a short `-x` option, `--`, or an option name that is a prefix of `--to` or `--run` is ESCAPE. Both attempts decided from the normalised words `ws` and let bare words through.

steps:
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
