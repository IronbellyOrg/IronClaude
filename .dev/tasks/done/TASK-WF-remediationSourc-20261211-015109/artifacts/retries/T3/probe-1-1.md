6b05aad5d15a8dc49f665e42ed0705a7f39acf01
family: per-file-process
defect form: a shell loop that starts one external command (rm) per file inside orca_tab_session or orca_tab_prune, against the plan text 'starts no process per tab file'
search command: grep -n -E -e 'do rm -f' -- src/superclaude/skills/ccsession-tag/ccsession
before:
764:      while IFS= read -r dead; do rm -f "$dead"; done
coupled sites: the dead-entry removal loop in orca_tab_prune (T3) and the duplicate removal loop in orca_tab_session (T2, same function, same family); no other tab-file loop remains
after:
(no hits)
766:    [ "${#dead[@]}" -eq 0 ] || rm -f -- "${dead[@]}"
802:    [ "${#dup[@]}" -eq 0 ] || rm -f -- "${dup[@]}"
