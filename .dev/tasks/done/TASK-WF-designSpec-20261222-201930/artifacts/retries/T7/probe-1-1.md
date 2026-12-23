27f61ec3f82b95c429eba5fef57c416612752072

## wave7-identification

defect: pr-lookup refuses a log that sits only in pr-submit default folders as log_unattributed, instead of applying the identification rule with that log as the recorded failure.

command: grep -nE 'w7_ident|w7_with_log|own_log|log_unattributed|prior_failure|person_run_unfinished|pr-monitor' src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log

coupled sites: v_pr_lookup own/default-folder branch; w7_with_log (run-folder log, case on the last terminal event); w7_ident (candidate scan of run folders and .dev/pr-monitor, the five checks); prior_failure and own_log; wc_wave7 (wave-check 7 reads only the newest run folder, so it keeps no_run_log for a default-folder-only log).

before:
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2371:# w7_ident: the identification rule. F_ holds the recorded failure of log W7_LOG (number
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2375:w7_ident() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2382:    for c in "$RUN_REL"/pr-submit*/monitor-run-"$n".jsonl .dev/pr-monitor/pr-"$n"-*/monitor-run-"$n".jsonl; do
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2425:            "") w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run_unfinished ${passed[0]}" ;;
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2431:# w7_with_log: the newest folder holds exactly one log (W7_LOGS[0]). Sets W7_KIND to ok_clean,
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2433:w7_with_log() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2453:            prior_failure "$W7_LOG" "$n"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2462:                    w7_ident
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2475:        *) w7_ident ;;
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2479:# prior_failure <log> <number>: succeeds (W7_PRIOR is that log and the JS_ variables hold it)
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2482:prior_failure() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2504:# own_log <number>: the log of the pull request in the run's own newest folder that has one.
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2505:own_log() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2527:    w7_with_log
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2552:        w7_with_log
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2593:    own=$(own_log "$num")
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2595:    for log in "$RUN_REL"/pr-submit*/monitor-run-"$num".jsonl .dev/pr-monitor/pr-"$num"-*/monitor-run-"$num".jsonl; do
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2604:        refuse E-SKC-PR-LOOKUP log_unattributed "pr=$num log=$log is not in a folder of this run"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2608:    w7_with_log
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2610:    [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:404:wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:408:pr: done 7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:487:wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision ambiguous_person_runs .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl .dev/pr-mon
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:492:wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run_unfinished .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:578:pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is not in a folder of this run
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:587:pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl


after (command run after the fix and after the re-run section was appended to t7-smoke.log):
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2373:# w7_ident: the identification rule. F_ holds the recorded failure of log W7_LOG (number
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2377:w7_ident() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2384:    for c in "$RUN_REL"/pr-submit*/monitor-run-"$n".jsonl .dev/pr-monitor/pr-"$n"-*/monitor-run-"$n".jsonl; do
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2427:            "") w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run_unfinished ${passed[0]}" ;;
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2433:# w7_with_log: the newest folder holds exactly one log (W7_LOGS[0]). Sets W7_KIND to ok_clean,
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2435:w7_with_log() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2455:            prior_failure "$W7_LOG" "$n"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2464:                    w7_ident
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2477:        *) w7_ident ;;
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2481:# prior_failure <log> <number>: succeeds (W7_PRIOR is that log and the JS_ variables hold it)
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2484:prior_failure() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2506:# own_log <number>: the log of the pull request in the run's own newest folder that has one.
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2507:own_log() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2529:    w7_with_log
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2554:        w7_with_log
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2595:    own=$(own_log "$num")
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2597:    for log in "$RUN_REL"/pr-submit*/monitor-run-"$num".jsonl .dev/pr-monitor/pr-"$num"-*/monitor-run-"$num".jsonl; do
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2613:            w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$log"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2616:            w7_ident
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2620:        w7_with_log
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2622:        [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:404:wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:408:pr: done 7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:487:wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision ambiguous_person_runs .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl .dev/pr-mon
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:492:wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run_unfinished .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:578:pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is not in a folder of this run
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:587:pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:700:#   before: pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is not in a folder of this run
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:706:################ R1. F1.1: one OPEN row, no log in the run's folders, a log only in .dev/pr-monitor/pr-7-<time>/
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:765:pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:770:pr: refused E-SKC-STEP-FAILED unreadable_log reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:780:pr: done 7 https://github.com/skc-t7.wKw14B/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222-b/monitor-run-7.jsonl
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:790:pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/pr-monitor/pr-7-20261222-b/monitor-run-7.jsonl:same_repository

## lookup-parse

defect: a lookup row that has not six tab-separated fields, or whose number is not digits, is not refused as read_failed where the rows are loaded, so later steps read it as a mismatch or a match with empty fields.

command: grep -nE 'pr_list_rows|lk_load|lk_match|lk_url|LK_ROWS|read_failed' src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log

coupled sites: pr_list_rows (the gh read, where the rows are loaded); lk_load (LK_ROWS, LK_OK); lk_match (wave-check identification check 3); lk_url (the url of the done line); v_pr_lookup (row count, the IFS read of six fields, the mismatch and closed lines).

before:
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2114:LK_ROWS=""
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2301:# pr_list_rows: the one read-only pull request lookup, one tab separated row per pull request.
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2304:pr_list_rows() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2306:    out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq '.[] | [.number, .state, 
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2310:# lk_load: make the lookup once; LK_OK is 1 when it was read.
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2311:lk_load() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2314:    if LK_ROWS=$(pr_list_rows); then
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2316:        LK_ROWS=$(printf '%s\n' "$LK_ROWS" | sed '/^$/d')
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2319:        LK_ERR=$LK_ROWS
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2320:        LK_ROWS=""
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2324:# lk_match <number>: success when the lookup found exactly one row, number <number>, with this
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2326:lk_match() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2327:    lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2337:    ' <<<"$LK_ROWS"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2340:# lk_url <number>: the URL the lookup gives for the pull request, else "#<number>".
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2341:lk_url() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2344:        lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2345:        [ "$LK_OK" != 1 ] || u=$(awk -F'\t' -v n="$1" '$1 == n {print $3; exit}' <<<"$LK_ROWS")
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2397:        { [ "$JS_HEAD_N" -gt 0 ] && [ "$JS_HEAD_BAD" = 0 ] && lk_match "$n"; } || fails+="${fails:+,}same_head_branch"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2555:                lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2556:                printf 'pr: done %s %s\n' "$W7_N" "$(lk_url "$W7_N")"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2559:                lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2560:                printf 'pr: done %s %s person-run=%s\n' "$W7_N" "$(lk_url "$W7_N")" "$W7_PERSON"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2571:    lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2576:    nrows=$(printf '%s\n' "$LK_ROWS" | grep -c . || true)
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2583:        refuse E-SKC-PR-LOOKUP ambiguous "numbers=$(cut -f1 <<<"$LK_ROWS" | paste -sd, -)"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2585:    IFS=$'\t' read -r num state url head bse cross <<<"$LK_ROWS"
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:573:pr: refused E-SKC-PR-LOOKUP read_failed

after (command run after the fix and after the re-run section was appended to t7-smoke.log):
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2114:LK_ROWS=""
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2301:# pr_list_rows: the one read-only pull request lookup, one tab separated row per pull request.
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2304:pr_list_rows() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2306:    out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq '.[] | [.number, .state, 
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2308:    printf '%s\n' "$out" | awk -F'\t' 'NF && (NF != 6 || $1 !~ /^[0-9]+$/) { bad = 1 } END { exit bad }' || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2312:# lk_load: make the lookup once; LK_OK is 1 when it was read.
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2313:lk_load() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2316:    if LK_ROWS=$(pr_list_rows); then
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2318:        LK_ROWS=$(printf '%s\n' "$LK_ROWS" | sed '/^$/d')
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2321:        LK_ERR=$LK_ROWS
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2322:        LK_ROWS=""
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2326:# lk_match <number>: success when the lookup found exactly one row, number <number>, with this
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2328:lk_match() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2329:    lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2339:    ' <<<"$LK_ROWS"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2342:# lk_url <number>: the URL the lookup gives for the pull request, else "#<number>".
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2343:lk_url() {
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2346:        lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2347:        [ "$LK_OK" != 1 ] || u=$(awk -F'\t' -v n="$1" '$1 == n {print $3; exit}' <<<"$LK_ROWS")
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2399:        { [ "$JS_HEAD_N" -gt 0 ] && [ "$JS_HEAD_BAD" = 0 ] && lk_match "$n"; } || fails+="${fails:+,}same_head_branch"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2557:                lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2558:                printf 'pr: done %s %s\n' "$W7_N" "$(lk_url "$W7_N")"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2561:                lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2562:                printf 'pr: done %s %s person-run=%s\n' "$W7_N" "$(lk_url "$W7_N")" "$W7_PERSON"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2573:    lk_load
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2578:    nrows=$(printf '%s\n' "$LK_ROWS" | grep -c . || true)
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2585:        refuse E-SKC-PR-LOOKUP ambiguous "numbers=$(cut -f1 <<<"$LK_ROWS" | paste -sd, -)"
  src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2587:    IFS=$'\t' read -r num state url head bse cross <<<"$LK_ROWS"
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:573:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:697:# Change: creator.sh pr_list_rows refuses a lookup row that is not six tab-separated fields with a numeric first field as read_failed (F1.2); v_pr_lookup applies the identification 
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:820:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:825:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:830:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:835:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:839:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:844:pr: refused E-SKC-PR-LOOKUP read_failed
  .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:849:pr: refused E-SKC-PR-LOOKUP read_failed
