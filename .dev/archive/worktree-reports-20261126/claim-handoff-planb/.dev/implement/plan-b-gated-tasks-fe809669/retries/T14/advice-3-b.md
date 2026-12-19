model: fable family: unknown rung: fallback
family-fallback: no GPT spawn path verified on this install (retry.md, Model ladder); spawned on the strongest reachable model
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed: marked met at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-1.md:2`. The marker-path bind and the chain test are at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:230-234` and `:342-350`. | No change to these tests. Re-run them after the guard edit. |
| T14.AC2 | Not missed: marked met at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-1.md:3`. The default arm that blocks every other orca verb is untouched at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:172`. | Keep the allowed cases. Add three (step 4) showing that quoted free text with `;`, `(`, `&`, or the words `--to dispatch:x` inside one quoted body, is still allowed. |
| T14.AC3 | Every attempt decides `--to` on `ws`, the normalised words of one segment (`/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:165-169`). Those words are not the real arguments: expansions (`/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-1.md:7`), a continuation and a glob (`/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-2.md:4-5`) each put a `--to` on the real command line that `ws` never shows. The unreviewed raw-form gate (`attempt-2.diff:162-164`) only adds a precondition and still reads `ws`. From my reading of the diff (not run), two forms still pass it. (1) The gate admits `;` and `|` inside a quoted string (`attempt-2.diff:162`, allowed test `attempt-2.diff:257`), and those characters start a new segment (`/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/sc-issue-launch-level-hook.md:135`), so `--phase "a|b" --to dispatch:x` puts the `--to` in a segment the loop at `attempt-2.diff:165` never reads. (2) `--to "run:r1,dispatch:x"` is checked as the word `run:r1` (`attempt-2.diff:167`), because the comma becomes a space in the word view. | Decide the rule on the real arguments, read from the raw command (steps 1-3). Add the negative cases of step 4. |
| T14.AC4 | Not missed: marked met at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-1.md:5`. The forged-release test is at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-2.diff:353-361`. | No change to `release.py`, `cli.py` or `test_release.py`. |
| T14.AC5 | Not missed: marked met at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-1.md:6`; 204 passed at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/extras-2.log:16`. The one edited existing case (`attempt-2.diff:183-184`) stays ESCAPE under the new rule. | After the guard edit, copy it byte for byte to the plugin mirror (step 5) and run the AC command (step 6). |

differs-by: the `--to` rule is decided once per command on the real argument list, tokenised from the raw command after the whole raw command is anchored as exactly one `orca orchestration send|ask` call; the normalised words `ws` are no longer read for the address at all (every earlier attempt kept the `ws` loop at `attempt-2.diff:165-171`).

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/scripts/launch-level-guard.sh`, replace the whole `'orchestration send' | 'orchestration ask')` arm body (`attempt-2.diff:154-171`) with a flag only: `'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops`. Add `LL_SA=0` on the line that sets `LL_CL=0 LL_CF=0`.
2. Directly after the existing line `[ "$LL_CL$LL_CF" = 11 ] && LL_CLASSES+='ESCAPE '`, add this block (outside the `# >>> normalise` block):
```bash
            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker may message only
            # its coordinator. The words above are not the real arguments (quotes are
            # gone and a quoted ";" or "|" starts a new segment), so the rule reads the
            # raw command: exactly one orca orchestration send|ask call, on one line,
            # made of plain words and quoted strings with no expansion; its real
            # arguments hold no --to other than run:<id> and no --run.
            if [ "$LL_SA" = 1 ]; then
                LL_RE_TOK='([A-Za-z0-9_.:=@/+-]+|"[^"$`\\]*"|'\''[^'\'']*'\'')'
                LL_RE_CALL="^ *orca +orchestration +(send|ask)( +${LL_RE_TOK})* *\$"
                LL_RE_ARG="^ +${LL_RE_TOK}( .*|)\$"
                LL_RE_RUN='^run:[A-Za-z0-9_-]+$'
                LL_BADTO=1
                if [[ $cmd != *$'\n'* ]] && [[ $cmd =~ $LL_RE_CALL ]]; then
                    LL_BADTO=0 LL_WANT=0 LL_K=0 LL_REST=" $cmd"
                    # shortcut: 64 words at most, so the loop cannot outlast the hook's 5 second limit; raise it only with a timing test.
                    while [ "$LL_K" -lt 64 ] && [[ $LL_REST =~ $LL_RE_ARG ]]; do
                        LL_K=$((LL_K + 1))
                        LL_A=${BASH_REMATCH[1]} LL_REST=${BASH_REMATCH[2]}
                        case $LL_A in \"* | \'*) LL_A=${LL_A:1:${#LL_A}-2} ;; esac
                        if [ "$LL_WANT" = 1 ]; then
                            LL_WANT=0
                            [[ $LL_A =~ $LL_RE_RUN ]] || LL_BADTO=1
                            continue
                        fi
                        case $LL_A in
                        --to) LL_WANT=1 ;;
                        --to=*) [[ ${LL_A#--to=} =~ $LL_RE_RUN ]] || LL_BADTO=1 ;;
                        --to* | --run | --run=*) LL_BADTO=1 ;;
                        esac
                    done
                    [ "$LL_WANT" = 1 ] && LL_BADTO=1               # --to with no value
                    case $LL_REST in *[!\ ]*) LL_BADTO=1 ;; esac   # words left over: fail closed
                fi
                [ "$LL_BADTO" = 1 ] && LL_CLASSES+='ESCAPE '
            fi
```
3. Keep the 64-word bound and the leftover test together. The hook is killed after 5 seconds (`/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/hooks.json:67-68`), and a killed hook would not block.
4. In `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard_worker.py`, keep every existing case and add the following.
   - Blocked (LL-ESCAPE):
     - `HEARTBEAT + ' --phase "a|b" --to dispatch:ctx_o'`
     - `HEARTBEAT + ' --body "x; y" --to @all'`
     - `HEARTBEAT + " --body '(a) & b' --to=dispatch:ctx_o"`
     - `HEARTBEAT + ' --to "run:r1,dispatch:ctx_o"'`
     - `HEARTBEAT + ' --to "run:r1 @all"'`
     - `HEARTBEAT + ' "--to" "@all"'`
     - `"ORCA_X=1 " + HEARTBEAT`
     - `"env " + HEARTBEAT`
     - `HEARTBEAT + " --body 'two\nlines'"`
     - `"orca orchestration send " + "a " * 30000 + "--to dispatch:ctx_o"`, with an assertion that this run takes under 5 seconds.
   - Allowed:
     - `HEARTBEAT + ' --body "ready; please approve (issue 9) & reply"'`
     - `HEARTBEAT + ' --to "run:run_93bf"'`
     - `HEARTBEAT + " --body 'do not use --to dispatch:x'"`
5. Copy the guard byte for byte to `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev`; do not stage `.claude/`.
6. Run `uv run pytest tests/hooks/ -k launch_level -v` and `uv run pytest tests/issue_pipeline/test_release.py -v`.
7. Not verified (I have no shell): the block in step 2 and the two bypasses in the T14.AC3 row come from reading, not from a run; the step 4 cases are the check. Not closed, and the same before this task for every orca verb: a command that never shows the word `orca` to the guard (for example `O=orca; $O orchestration send --to dispatch:x`). Whether Orca accepts a shortened `--t` or a short flag for the recipient is unknown.
