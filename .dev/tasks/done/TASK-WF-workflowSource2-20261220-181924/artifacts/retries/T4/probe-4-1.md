002254171132d049e830512890b8abdcdd5f6a71
family: exit-status
defect form: a verb prints a success LIVE line and exits 0 when the orca command it depends on gave no answer (here: a failed screen read ends the wait as idle).
command: grep -n -e 'orca terminal read' -e 'how=idle' -e 'st=${st:-' -e 'never read as exited' -e 'grep -vxF' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
before:
180:    orca terminal read --terminal "$h" --screen --environment "$E" >"$tmp" 2>&1 && st=$(sed -n 's/^status: //p' "$tmp" | head -n 1)
182:    st=${st:-$(field .result.wait.status "$w")}
186:    elif [ "$(field .result.wait.satisfied "$w")" = true ]; then how=idle
187:    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
226:        st=$(orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | sed -n 's/^status: //p' | head -n 1)
230:    grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$"
coupled sites: the read in wait_and_read (its failure is lost), the status fallback after it, the idle branch; the read in cmd_close (already refuses on no answer); the run-file rewrite line (gets the shortcut comment for F4.2).
after:
180:    orca terminal read --terminal "$h" --screen --environment "$E" >"$tmp" 2>&1 && st=$(sed -n 's/^status: //p' "$tmp" | head -n 1) || read_ok=0
182:    st=${st:-$(field .result.wait.status "$w")}
186:    elif [ "$read_ok" = 0 ]; then reason=read_failed # no screen: never idle
187:    elif [ "$(field .result.wait.satisfied "$w")" = true ]; then how=idle
188:    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
227:        st=$(orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | sed -n 's/^status: //p' | head -n 1)
231:    grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$" # shortcut: no lock, a handle open appends during this rewrite is lost; add flock if groups share one environment
red/green: test_send_with_no_screen_is_never_idle failed against attempt 4's wait (exit 0, LIVE idle) and passes now.
