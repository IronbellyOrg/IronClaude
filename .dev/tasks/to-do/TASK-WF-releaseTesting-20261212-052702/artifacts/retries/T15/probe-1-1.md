ce14b16dcc376ab04dd18054c140f8033dd497e9
family: post-dedup
command: grep -n -F -e find_existing_record -e already_final src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
before:
139:#           already_final record parent=#<P> commit=<sha> decision=<d>   exit 0, then the 920:# find_existing_record 923:find_existing_record() { 941:    find_existing_record 943:        printf 'already_final record parent=#%s commit=%s decision=%s\n' "$P" "$HEAD_SHA" "$DECISION" 
family: follow-up
command: grep -n -F -e follow_up -e FOLLOW_UP -e follow-up src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
before:
109:#   QUESTION follow_up 663:(if (.mediums | length) > 0 then "QUESTION follow_up 854:    body=${body//'{{FOLLOW_UP}}'/none} 
family: check-strictness
command: grep -n -E "tr -d|version\\b|RECORD ok" src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
before:
97:#   BUILD parent=#<P> head=<sha> version=<v> passes=<n> of 3 fix_cycles=<n> of 2 150:#     RECORD ok commit=<sha> version=X.Y.Z parent=<n>             exit 0 193:REC_VERSION=""    # the version read from pyproject.toml at the live head 506:        other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ') 652:"BUILD parent=#\($P) head=\($H) version=\($V) passes=\(.passes) of 3 fix_cycles=\([.passes - 1, 0] | max) of 2", 676:# read_version 677:read_version() { 679:        awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }') 681:        refuse gh_failed "cannot read a version from pyproject.toml at ${HEAD_SHA 887:    read_version 985:    mapfile -t lines < <(tr -d '\r' <"$1") 1041:    [[ "${REC[version]}" =~ ^[0-9A-Za-z.+-]+$ ]] || check_refuse unreadable "the version of the record is not readable" 1049:    printf 'RECORD ok commit=%s version=%s parent=%s\n' "${REC[commit]}" "${REC[version]}" "$P" 
coupled sites: post and check and render_record, the header comment of record.sh, the build report line about the follow up, the usage text, the tests of post and check
after: post-dedup: record.sh:142 record.sh:144 record.sh:510 record.sh:943 record.sh:946 record.sh:981 record.sh:983
after: follow-up: record.sh:9 record.sh:109 record.sh:139 record.sh:141 record.sh:142 record.sh:210 record.sh:249 record.sh:261 record.sh:302 record.sh:686 record.sh:877 record.sh:956 record.sh:958 record.sh:963 record.sh:964 record.sh:966 record.sh:971 record.sh:974
after: check-strictness: record.sh:97 record.sh:155 record.sh:162 record.sh:202 record.sh:222 record.sh:529 record.sh:675 record.sh:699 record.sh:700 record.sh:702 record.sh:704 record.sh:910 record.sh:1094 record.sh:1102
