dcde61baae3b59a4be2bab779013f19e35bfa88d
family: comment-claim (a code comment states that a test pins the literal, but no such test exists)
command: grep -n -F -e "a test pins" -- src/superclaude/cli/sweep/report.py
before:
41:# Must equal ``classify.NOTE_NO_CONTRACT``; a test pins that.
coupled sites: none (the explanation line and heading make no claim about tests)
after:
(no matches)
