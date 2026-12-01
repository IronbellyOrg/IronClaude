87bb72031a5d1894c61062004fb693a0eeabbce2
# probe for review r1-2 (family jq-regex-trailing-newline)
defect form: a jq test("^...$") anchor accepts a trailing newline, so a value the plan says must match ^...$ exactly is logged with a newline
command: grep -n -F -e 'test(' src/superclaude/hooks/scripts/worker-stop-guard.sh
before:
  189:            sid: (.session_id | if type == "string" and test($re) then . else null end),
  190:            hev: (.hook_event_name | if type == "string" and test("^[A-Za-z]{1,32}$") then . else null end),
  191:            keys: ([keys[] | select(test("^[A-Za-z0-9_]{1,64}$"))] | .[0:64])
coupled sites: the three jq test() calls above (sid, hev, keys); the bash [[ =~ ]] checks of WSG_ID_RE, env names, the mtime and the elapsed time are bash ERE, where $ matches only at the end of the string
after (re-run of the command):
  190:            sid: (.session_id | if type == "string" and test($re) then . else null end),
  191:            hev: (.hook_event_name | if type == "string" and test("^[A-Za-z]{1,32}\\z") then . else null end),
  192:            keys: ([keys[] | select(test("^[A-Za-z0-9_]{1,64}\\z"))] | .[0:64])
after-check: a trailing newline in session_id, hook_event_name or a key is now rejected (t2-run.log section 10)
