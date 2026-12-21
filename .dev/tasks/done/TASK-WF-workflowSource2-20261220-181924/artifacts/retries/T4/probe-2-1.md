002254171132d049e830512890b8abdcdd5f6a71
family: flag-parsing
defect form: an unquoted expansion of the flag-name list, whose optional names end in ?, is open to file-name matching in the caller's folder.
command: grep -n -e 'TAKES\[$VERB\]' -e '^set ' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
before (attempt 2, read from the checkpoint tree a2 = 930fbff69e32f65b70666f769c06e6a53ab89b45, the state before the brief-3 fix; this entry was written after the fix was applied, from that saved tree):
19:set -u -o pipefail
50:    [[ "$1" == --* && " ${TAKES[$VERB]//\?/} " == *" $name "* ]] || usage_error "$1 is not an option of $VERB"
56:for name in ${TAKES[$VERB]}; do # every flag without a ? is needed; only send's --line may be empty
123:set +eu; IFS=$' \t\n'; __rt_dir=$(pwd -P)
coupled sites: line 50 (the flag check builds a quoted string from TAKES, not open to matching); line 56 (the unquoted loop, the defect); the set line (where -f turns off matching for the whole local script). The workspace-side bash -s is a separate process and is not affected.
after:
19:set -f -u -o pipefail # -f: the ? names in TAKES must never match files
50:    [[ "$1" == --* && " ${TAKES[$VERB]//\?/} " == *" $name "* ]] || usage_error "$1 is not an option of $VERB"
56:for name in ${TAKES[$VERB]}; do # every flag without a ? is needed; only send's --line may be empty
123:set +eu; IFS=$' \t\n'; __rt_dir=$(pwd -P)
red/green: with the decoy files and cwd=tmp in the test helper but no -f, 5 of 11 live-session tests failed (missing --...); with -f, 11 passed.
