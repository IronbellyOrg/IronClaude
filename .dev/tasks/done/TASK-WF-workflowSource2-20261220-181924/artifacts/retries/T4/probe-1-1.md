002254171132d049e830512890b8abdcdd5f6a71
family: exit-status
defect form: a verb prints a success-shaped LIVE line and exits 0 when its remote command never ran.
command: grep -n -e 'LIVE check exit' -e 'on_ws 2>&1' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
before:
178:    } | on_ws 2>&1)
198:    } | on_ws 2>&1
200:    printf 'LIVE check exit=%s\n' "$rc"
coupled sites: 178 (setup already refuses setup_failed when its save marker is missing); 198-200 (check: no marker, exit code of coder ssh taken as the block's); ready's installed() read (an unreadable commit already leads to the update and then not_ready).

family: size
defect form: the script is longer than the plan's "about 200 lines".
command: grep -c -e '' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
before:
278
coupled sites: .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/t4-size.md:3 (states the count and must be rewritten with the new count).

family: header-accuracy
defect form: a header line of the script says something its code does not do.
command: grep -n -e '^# Output' -e 'screen' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
before:
8:# Output  : the block's, the update's or the screen's text, then one last line, always:
12:#   open, send  LIVE idle terminal=<h> screen=<file> (exit 0), or LIVE blocked ... reason=<r>,
229:        printf 'LIVE blocked terminal=%s reason=%s screen=%s\n' "$h" "$(jq -r '.error.code // "unknown"' <<<"$w" 2>/dev/null)" "${F[out]}"
coupled sites: every other header line (Usage, Contract, Bounds) is checked against the rewritten code in the same pass.
after:
156:    *) refuse_live ssh_failed "the setup block did not reach its save step on $WS: $(clip "$LAST")" ;;
165:printf "\n__RT_RAN %s\n" "$?"'
166:    [[ "$LAST" =~ ^__RT_RAN\ ([0-9]+)$ ]] || refuse_live ssh_failed "the check block did not run on $WS: $(clip "$LAST")"
167:    printf 'LIVE check exit=%s\n' "${BASH_REMATCH[1]}"
233
7:# Output  : ready, setup and check print the update's or the block's text; open and send write the
8:#           screen to --out. Then one last line, exit 0 only for LIVE ready, setup, check, idle and
28:    '       live-session.sh open --environment <name> --folder <folder> --line <text> --out <screen file> [--shell]'
29:    '       live-session.sh send --environment <name> --terminal <handle> --line <text> --out <screen file>'
171:# its screen to --out, print the last line; exit 0 only for idle.
test: tests/skills/test_release_testing_live_session.py::test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran
