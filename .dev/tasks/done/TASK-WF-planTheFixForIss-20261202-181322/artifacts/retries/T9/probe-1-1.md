4469c2378f2f921b51f1fc41093290806028fe22
family: claim-session-vs-work-agent
form: a sentence that gives the claim session (no Dispatch, retired in H5) the Run binding that only the coordinator-started work agent has
command: grep -n -F -e "started by `/sc:issue --claim`" -e "Claimed-session asks" -- src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
coupled sites: the two files above, and the H5 and H8 rows of the contract
src/superclaude/core/WORKER-CONTRACT.md:390:- **Asks from a claimed session (issue 980).** A session started by `/sc:iss
src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:26:Claimed-session asks: a session started by `/sc:i
after:
src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:26:Claimed-session asks: The agent that th
