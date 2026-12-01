#!/bin/bash
# Read-only commands behind .dev/estimation/evidence/source-survey.md. Run from the repository root:
#   bash .dev/estimation/evidence/source-survey-commands.sh | sed 's/[[:space:]]*$//'
# Every command is printed as "CMD: <text>" and then run from the same text, so the survey quotes this file exactly.
# Scratch lists live in a private folder under .dev/estimation/local/ that the exit trap removes.
set -u -o pipefail
umask 077
cd "$(git rev-parse --show-toplevel)" || exit 1
E=.dev/estimation
SID=4af79006e845
A=$HOME/.local/state/superclaude/issue-watch
W=$(mktemp -d -p $E/local)
trap 'rm -rf "$W"' EXIT
c() { printf 'CMD: %s\n' "$1"; eval "$1" 2>&1; }

echo "## snapshot $SID"
c 'jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt'
c 'jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt'
c 'wc -l < $W/pub.txt'
c 'wc -l < $W/priv.txt'

echo "## orca worker records"
c 'orca --help | sed -n "1,3p"'
c 'orca orchestration --help | sed -n "1,3p"'
c 'orca orchestration task-list --help | sed -n "3,3p"'
c 'orca orchestration worker-list --json > $W/workers.json'
c 'orca orchestration run-list --json > $W/runs.json'
c 'jq ".result.workers | length" $W/workers.json'
c 'jq ".result.runs | length" $W/runs.json'
c 'for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv'
c 'wc -l < $W/dispatch.tsv'
c 'cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -'
c 'cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l'
c 'awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l'
c 'awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l'
c 'cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"'
c 'cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"'
c 'cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"'
c 'cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt'
c 'wc -l < $W/orca-issues.txt'
c 'paste -sd" " - < $W/orca-issues.txt'
c 'comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -'
c 'comm -12 $W/orca-issues.txt $W/pub.txt | wc -l'
c 'jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -'
c 'jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"'
c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt'
c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l'
c 'grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt'
c 'wc -l < $W/task-issues.txt'
c 'comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -'
c 'comm -12 $W/task-issues.txt $W/pub.txt | wc -l'
c 'comm -12 $W/task-issues.txt $W/priv.txt | wc -l'
c 'sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l'
c 'orca host list'

echo "## issue-watcher audit records"
c 'grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py'
c 'grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5'
c 'grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py'
c 'find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort'
for r in IronClaude <non-public repository> IronOrca; do
  c "wc -l < $A/$r/audit.jsonl"
  c "head -1 $A/$r/audit.jsonl | jq -r .ts"
  c "tail -1 $A/$r/audit.jsonl | jq -r .ts"
  c "jq -r .created_at $A/$r/dispatch.json"
  c "jq '.entries | length' $A/$r/dispatch.json"
done
c 'head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts'
c 'cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt'
c 'wc -l < $W/watch-issues.txt'
c 'paste -sd" " - < $W/watch-issues.txt'
c 'comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -'
c 'comm -12 $W/watch-issues.txt $W/pub.txt | wc -l'
c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l'
c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -'
c 'cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""'
c 'cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""'
c 'cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l'

echo "## pull-request monitor run logs"
c 'grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py'
c 'grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3'
c 'find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt'
c 'wc -l < $W/prmon.txt'
c 'sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'grep -c "/worktrees/IronClaude/" $W/prmon.txt'
c 'grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt'
c 'sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt'
c 'wc -l < $W/stamps.txt'
c 'sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -'
c 'for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -'
c 'for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -'
c 'for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue'
c 'grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt'
c 'wc -l < $W/prmon-issues.txt'
c 'comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l'
c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -'
c 'jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt'
c 'for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l'
c 'for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt'
c 'wc -l < $W/other-prs.txt'
c 'comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l'
c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l'
c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l'
c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l'
c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l'

echo "## plan ledgers"
c 'find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l'
c 'ls .dev/tasks/done/*/progress.md | wc -l'
c 'for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
c 'grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"'
c 'n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
c 'n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
