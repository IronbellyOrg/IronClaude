model: claude-opus-5-5 family: claude rung: top (escalation 2, adviser A)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed. Review 3 marks it met (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/review-3.md:5). The worker is bound through the marker and a pending record (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/attempt-3.diff:313-317), and the chain test is at attempt-3.diff:458-466. | Keep `_bind_worker` and the chain test as they are. HEARTBEAT and ASK (attempt-3.diff:304-310) start with `orca orchestration send|ask` directly, so the new verb rule still reads them as send or ask. |
| T14.AC2 | Every non-send orca verb is blocked only through the verb pair taken from the word loop (attempt-3.diff:14-19). That loop skips every word starting with a dash, so `orca --foo status worktree create` and `orca --foo status orchestration dispatch x` are read as `status` and allowed (review-3.md:10). The other-verb tests never put an option before the verb (attempt-3.diff:427-441), so the 227 passing tests (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/extras-3.log:16) could not catch it. The implementer kept that parse and believed it was sound (/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/plan-b-gated-tasks-fe809669/retries/T14/approach-3.md:5). | The verb is the two words directly after `orca`, with nothing skipped. An option before the verb gives a pair that is not on the allow-list, so it is ESCAPE. The read-only pairs and the trailing `--help`/`-h` exemption apply only when the call is in plain form (step 1). Add the negative tests of step 3. |
| T14.AC3 | A3's raw-command address check runs only when the word loop has already reported `orchestration send`/`ask` (attempt-3.diff:18, :29, :36). With `orca --foo status orchestration send --to dispatch:x`, the loop reports `status`, so the address check never runs and the call is allowed (review-3.md:7, :10). | With the positional verb rule, that command reads as the pair `--foo status`, which is ESCAPE. A glob such as `orca *status orchestration send --to dispatch:x`, which the word view sees as `status`, is ESCAPE through the plain-form rule. Keep A3's address block (attempt-3.diff:217-265) unchanged. Add the step 3 cases, addressed to `dispatch:` and to `@all`. |
| T14.AC4 | Not missed. Marked met (review-3.md:8). The release helper is attempt-3.diff:121-192 and the forged-release LL-TAMPER test is attempt-3.diff:469-477. | No change to release.py, cli.py, test_release.py or these tests. |
| T14.AC5 | Not missed (review-3.md:9; extras-3.log:16). The verb-rule change has to keep every existing NONE case allowed. Only `orca --version` puts a dash word directly after `orca`, and no existing case has a glob character or an option before a trailing `--help`. | Leave existing lines in tests/hooks/test_launch_level_guard.py untouched. Copy the guard byte for byte to the plugin copy and run the exact AC command. |

differs-by: The orca verb is taken from the two words directly after `orca`, with no option skipping. Every earlier attempt kept the loop that skips dash words and takes the first two remaining words as the verb. Every allowed orca form other than send/ask (the read-only pairs, bare `orca --version`, and the trailing `--help`/`-h` exemption) must also be in plain form: no option before the verb or before the help word, and no `*?[{` in the normalised text T. A call that is not in plain form is ESCAPE.

steps:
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
