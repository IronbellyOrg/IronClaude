pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 14: Change the guard so a bound worker can ask and be released

Acceptance criteria:
- T14.AC1: The hook tests create the bound worker through the marker path (a prompt holding the marker and a pending record), and one test runs the whole chain on that worker: bound, `orchestration send` and `ask` allowed, `/sc:implement` blocked, release, `/sc:implement` allowed.
- T14.AC2: A bound worker session in the hook tests can run `orchestration send` and `ask` to the coordinator address chosen in Task 13 and is still blocked from `git push`, `gh pr create`, `/sc:implement` and every other orca verb.
- T14.AC3: Negative test (when Task 13 chose the coordinator-only address rule): a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked; when Task 13 instead recorded the residual risk, a test pins that sentence in the design note.
- T14.AC4: After the release step the worker can run `/sc:implement`; before it, it cannot; a forged release from the worker's own session is blocked as tampering (LL-TAMPER).
- T14.AC5: `uv run pytest tests/hooks/ -k launch_level -v` passes with all existing cases unchanged, including the byte-identity test of the plugin copy.

Steps:
1. In /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/scripts/launch-level-guard.sh, replace the body of the `orca)` arm (the `LL_W1= LL_W2=` line, the `for ((j = i + 1; ...))` loop and the `case "$LL_W1 $LL_W2"`) with:
```bash
                    orca)
                        # G2: w1, w2 are the two words right after orca. No option is skipped: a flag
                        # may take the next word as its value, so the verb Orca runs would be unknown.
                        LL_W1=${ws[i + 1]-} LL_W2=${ws[i + 2]-} LL_OPT=0 LL_GLOB=0
                        for ((j = i + 1; j < ${#ws[@]} - 1; j++)); do
                            case ${ws[j]} in -*) LL_OPT=1 ;; esac
                        done
                        # the word view drops * ? [ {, so a glob could turn into an option the guard never saw
                        case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
                        case "$LL_W1 $LL_W2" in
                        '--version ' | 'status '* | 'help '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
                            [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
                        'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops
                        *) case ${ws[${#ws[@]} - 1]} in --help | -h) [ "$LL_OPT$LL_GLOB" = 00 ] || LL_CLASSES+='ESCAPE ' ;; *) LL_CLASSES+='ESCAPE ' ;; esac ;;
                        esac ;;
```
   `'--version '` now matches only a bare `orca --version`. Send and ask skip the glob check because A3's raw anchor (attempt-3.diff:222-223) already rejects unquoted glob characters, and a quoted `?` in the allowed ASK case (attempt-3.diff:341) must keep passing. Keep A3's `LL_SA` block after the word loops unchanged.
2. Copy the source guard byte for byte to /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/plugins/superclaude/hooks/scripts/launch-level-guard.sh.
3. In /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard_worker.py, keep every existing case. Add these to `test_a_bound_worker_cannot_address_another_worker_or_a_group`, each LL-ESCAPE:
   - `"orca --foo status orchestration send --to dispatch:ctx_o"`
   - `"orca --foo status orchestration send --to @all"`
   - `"orca --json orchestration send --to dispatch:ctx_o"`
   - `"orca --version orchestration send --to dispatch:ctx_o"`
   - `"orca *status orchestration send --to dispatch:ctx_o"`
   - `"orca ?tatus orchestration ask --to @all"`

   Add these to `test_every_other_orca_word_stays_blocked_for_a_bound_worker`:
   - `"orca --foo status orchestration dispatch x"`
   - `"orca --foo status worktree create --name x"`
   - `"orca --foo worktree list worktree create"`
   - `"orca orchestration dispatch x --note --help"`
   - `"orca * --help"`
   - `"orca worktree list *"`

   Add one allowed test for a bound worker covering `"orca status"`, `"orca --version"`, `"orca worktree list"`, `"orca list --help"` and `"orca agent launch -h"`.
4. Do not change any existing line in /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard.py. Its NONE_BASH orca cases (`orca status`, `orca status --json`, `orca --version`, the read-only pairs, `orca list --help`, `orca agent launch -h`) all stay plain form.
5. Run `uv run pytest tests/hooks/ -k launch_level -v` and `uv run pytest tests/issue_pipeline/test_release.py -v`, then `make sync-dev`. Stage only `src/`, `plugins/`, `tests/` and `.dev/tasks`, never `.claude/`.

The step 1 block and its effect on the existing cases come from reading the code, not from a run; the step 3 tests are the check. A bound session will now also get ESCAPE for an allowed read-only orca call in a command with a glob character anywhere, for example `orca worktree list; ls *.md`, which is more blocking than needed. Still open, as before this task: an orca call that never shows the word `orca` to the guard (`$O orchestration send ...`).

differs-by: The orca verb is taken from the two words directly after `orca`, with no option skipping. Every earlier attempt kept the loop that skips dash words and takes the first two remaining words as the verb. Every allowed orca form other than send/ask (the read-only pairs, bare `orca --version`, and the trailing `--help`/`-h` exemption) must also be in plain form: no option before the verb or before the help word, and no `*?[{` in the normalised text T. A call that is not in plain form is ESCAPE.
