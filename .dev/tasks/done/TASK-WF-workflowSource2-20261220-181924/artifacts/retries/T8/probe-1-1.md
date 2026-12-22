c14f93f4fff8fde3f0fa76254b108899baf528a3
family: placeholder-count-matches-template-marker
defect form: a check counts <...> text in a body copied from a template whose own comment lines hold <...> text.
command: grep -n -e 'grep -c' -e 'placeholders left' docs/testing/release/G01-routing-help.md
before:
258:echo "placeholders left: $(grep -c '<[^>]*>' "$G01_BODY")"
coupled sites: G06 Step 5 (Task 9) copies no template body, so no other site counts placeholders; the Expected result line names placeholders left: 0.
after:
258:echo "placeholders left: $(grep -v '^<!--' "$G01_BODY" | grep -c '<[^>]*>')"   # the template's marker comment is not a placeholder
263:**Expected result:** Claude copies `~/.claude/ISSUE-BACKLOG.md` to a temporary file, fills every section in the copy, and runs `gh issue
