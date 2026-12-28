argv: uv run python .dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/t4-doc-checks.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=35 of=35 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/t4-doc-checks-20261227T171408Z-99e2e46f.log sha256=99e2e46f27a9a2f11b775952fc87a1aaa4ff5ed230f636475db388e73126329f bytes=1413 lines=35 redactions=0
@@ raw 1-35 sha256=99e2e46f27a9a2f11b775952fc87a1aaa4ff5ed230f636475db388e73126329f
ok   P2 role seat
ok   P2 arm kind review
ok   P2 config ftd-B for arm B
ok   P2 config ftd-A for arm A
ok   P3 unit <step>-<ask> under private
ok   P3 models.jsonl under private
ok   P3 asked and launched model are the caller's
ok   P4 four counters from the result's usage
ok   P4 identifier from the assistant message
ok   P5 a lacking counter is invalid
ok   P5 and retried by the supervisor
ok   P5 a missing identifier is null and valid
ok   P6 a seen identifier makes the later call a fault
ok   P6 the step adds its earlier asks
ok   P6 the step adds its earlier attempts
ok   P7 code 124 timed out is True
ok   P7 600 s timed out is True
ok   P7 599.9 s timed out is False
ok   P7 a timed-out call is not retried
ok   P8 the arm's own words
ok   P8 the outside words
ok   P8 a time limit is judged first
ok   P9 an empty folder as XDG_CACHE_HOME
ok   P9 the repository's model list is loaded
ok   P10 asked once more as ask 2
ok   P10 with the same prompt
ok   P10 only once
ok   limit: a rare line break loses the event
ok   limit: half a character passes the check and cannot be written (UnicodeEncodeError)
ok   limit: a blank served line hides the other name
ok   limit: a discarded attempt's identifier is not checked
ok   limit: the models.jsonl row does not show a missing counter
ok   limit: three private functions of the supervisor
ok   limit: each proxy start leaves one empty folder
0 failed
