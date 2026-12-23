start=1114f5a80eccf01a2ebdab3b999615aa69d0852a
## family=gateway-address-printed
Defect form: text says the gateway address is never printed or written, but a file the run writes holds it.
Command: grep -n -E 'never printed|never print|ever printed|192[.]168[.]' src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py tests/skills/test_allowed_files_eval.py .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr
before:
- eval_allowed_files.py:811 (resolve_upstream docstring), :1269 (describe_proxy docstring), :1402 (--upstream help): claim the address is never printed.
- test_allowed_files_eval.py:1192: a comment that a preview never prints the host.
- probe-notes.md:29: no gateway address is ever printed.
- probe-candidate/proxy.log.stderr:1 and probe-gold/proxy.log.stderr:1 hold the address.
Coupled sites: start_call_proxy (writes the stderr file), stop_call_proxy (the one place every call ends), the proxy log of each call, the staged copy of both probe folders (git add .dev/tasks again after the redaction).
after:
- eval_allowed_files.py:818 (resolve_upstream docstring) now says the script never prints the URL and stop_call_proxy redacts the proxy's log and error file; :1453 (--upstream help) says the same; :1319 (describe_proxy docstring) is true as written (the preview prints no host).
- eval_allowed_files.py redact_gateway and stop_call_proxy: the full URL, the host:port and the host become <gateway> in the call's proxy.log and proxy.log.stderr after the proxy exited; loopback is left alone.
- No 192.168 left in the two probe stderr files or anywhere under the eval artifacts (grep -n output empty); tests test_redaction_removes_the_gateway_address_in_every_form_and_keeps_the_rest and test_the_real_proxy_start_line_is_redacted_when_the_call_ends.
- probe-notes.md item 4 states the redaction and the by-hand redaction of the two probe 2 folders.
## family=shared-log-overclaim
Defect form: text says a foreign line in the shared log can never make a row served, but a foreign line that names the expected model can.
Command: grep -n -E 'never .{0,40}served|foreign line|no other session' src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py tests/skills/test_allowed_files_eval.py .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
before:
- eval_allowed_files.py:38 (module docstring), :757-758 (attribute docstring), :1384 (--shared-log help).
- test_allowed_files_eval.py:798 comment, probe-notes.md:27 (the correction text, rule 2).
after:
- eval_allowed_files.py:37-41 (module docstring), :760-766 (attribute docstring) and :1418-1435 (--shared-log help) now say the shared log is for rehearsal only and cannot prove attribution; a foreign line naming another model gives unknown, a matching foreign line can still give served.
- test_a_foreign_line_that_matches_the_request_can_still_make_a_shared_row_served pins that limit; probe-notes.md rule 2 states it; the comment at test_allowed_files_eval.py:799-800 is accurate.
- 713 targeted tests pass (artifacts/task6-tests.log:44).
Coupled sites: attribute() behaviour is unchanged; the claim, the help text, the notes and a test for the foreign matching line change.
