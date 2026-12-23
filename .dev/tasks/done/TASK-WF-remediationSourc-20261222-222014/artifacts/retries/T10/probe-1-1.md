11d308816dac1654480d0fbd10e95799a2fd2eed
family changelog-overclaim
defect form: a changelog line that words the change as closing or fixing issue 1622 as a whole
search command: grep -n -i -e "clos" -e "fix" -e "resolv" -- CHANGELOG.md
before-output (lines 1 to 14 only): 7 the heading "closes six open review findings of PR 1610 (issue 1622)"; 9 "does not claim to fix it as a whole"; 10 "Five fixes in the hook and its claim script"
coupled sites: line 9 (states the entry only refs the issue), line 12 (the residuals), the plan Task 10 sentence "Do not word any line as a fix of issue 1622 as a whole"
after: the heading names the change for six review findings with "refs only"; line 10 says "Five changes"; line 9 is unchanged
