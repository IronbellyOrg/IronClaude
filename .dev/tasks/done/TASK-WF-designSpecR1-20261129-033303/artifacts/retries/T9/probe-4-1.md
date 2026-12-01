d79cc5bbbd7c1bf29ee659755c8193497f1a29d4
family pr-monitor-key-schema
defect form: the survey reads pull request number, repository, timestamp and event type from one key name (pr_number, timestamp, event_type), but the 46 monitor files use several key sets (pr_number; pr as a number or as an object with repo and number; repo; timestamp or ts; event_type or event), so counts and statements about the <non-public repository>, orca-port-evidence and .local/state files are false
search: grep -n -E 'pr_number|name no repository|no .timestamp. key|distinct pull request numbers|event_type|\.timestamp|prmon.txt' .dev/estimation/evidence/source-survey.md .dev/estimation/evidence/source-survey-commands.sh
before:
.dev/estimation/evidence/source-survey.md:103:- **Issue coverage count:** the file names a pull request number. The IronClaude worktree folders named `issue-<N>` hold 19 distinct issue numbers, 16 of them among the 55 snapshot iss
.dev/estimation/evidence/source-survey.md:104:- **Identifies an issue:** no; the field is `pr_number`. The issue is reached through the linked pull request, which the dataset records already hold.
.dev/estimation/evidence/source-survey.md:110:find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt    # source-survey-commands.sh:85
.dev/estimation/evidence/source-survey.md:111:wc -l < $W/prmon.txt    # source-survey-commands.sh:86
.dev/estimation/evidence/source-survey.md:112:sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-surve
.dev/estimation/evidence/source-survey.md:113:grep -c "/worktrees/IronClaude/" $W/prmon.txt    # source-survey-commands.sh:88
.dev/estimation/evidence/source-survey.md:114:grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt    # source-survey-commands.sh:89
.dev/estimation/evidence/source-survey.md:115:sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt    # source-survey-commands.sh:90
.dev/estimation/evidence/source-survey.md:118:grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt    # source-survey-commands.sh:93
.dev/estimation/evidence/source-survey.md:121:for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:
.dev/estimation/evidence/source-survey.md:122:for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".event_type" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:97
.dev/estimation/evidence/source-survey.md:124:for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -u > $W/coder-prs.txt    # source-survey-commands.sh:99
.dev/estimation/evidence/source-survey.md:127:for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l    # source-survey-commands.sh:102
.dev/estimation/evidence/source-survey.md:128:for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -    # source-survey-commands.sh:103
.dev/estimation/evidence/source-survey.md:129:for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | paste -sd" " -    # source-survey-commands.sh:104
.dev/estimation/evidence/source-survey.md:155:- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and under `.local/state` (1 file).** The `pr_number`, `timestamp` and `event_type` keys name no repository, so t
.dev/estimation/evidence/source-survey.md:156:  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l`
.dev/estimation/evidence/source-survey.md:157:  - Output: `3` (3 distinct pull request numbers)
.dev/estimation/evidence/source-survey.md:158:  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -`
.dev/estimation/evidence/source-survey.md:160:  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | paste -sd" " -`
.dev/estimation/evidence/source-survey.md:161:  - Output: nothing was printed (the file has no `timestamp` key).
.dev/estimation/evidence/source-survey.md:163:  - Command tried: `find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt`
.dev/estimation/evidence/source-survey.md:164:  - Output: nothing printed; the list was then counted with `wc -l < $W/prmon.txt`, which printed `46` (files). The search covers this host only.
.dev/estimation/evidence/source-survey-commands.sh:85:c 'find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt'
.dev/estimation/evidence/source-survey-commands.sh:86:c 'wc -l < $W/prmon.txt'
.dev/estimation/evidence/source-survey-commands.sh:87:c 'sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
.dev/estimation/evidence/source-survey-commands.sh:88:c 'grep -c "/worktrees/IronClaude/" $W/prmon.txt'
.dev/estimation/evidence/source-survey-commands.sh:89:c 'grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt'
.dev/estimation/evidence/source-survey-commands.sh:90:c 'sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt'
.dev/estimation/evidence/source-survey-commands.sh:93:c 'grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt'
.dev/estimation/evidence/source-survey-commands.sh:96:c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
.dev/estimation/evidence/source-survey-commands.sh:97:c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".event_type" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -'
.dev/estimation/evidence/source-survey-commands.sh:99:c 'for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -u > $W/coder-prs.txt'
.dev/estimation/evidence/source-survey-commands.sh:102:c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l'
.dev/estimation/evidence/source-survey-commands.sh:103:c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -'
.dev/estimation/evidence/source-survey-commands.sh:104:c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | paste -sd" " -'
coupled sites: every figure in the monitor section, the table row for pull-request monitor run logs, and the UNVERIFIED entries for the monitor files; a rerun of the script also moves the watcher figures, so every line of the survey that quotes a figure from the saved output is coupled
