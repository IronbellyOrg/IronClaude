# Description given to /sc:issue --create

Agentic commits blocked too strictly

```What blocked the commit: The session's launch-level guard (a hook) refused git commit. The reason it gave: "Only a launch with --pipeline full --submit lets the agent commit."``` - this is a misinterpretation of the guardrail.  --pipeline full --submit allows the agent to commit and push to a PR without any human oversight however without --submit a human should still be allowed to instruct an agent, in the session to commit and push.  It still requires a human to give the go, or invoke pr-submit but it should NOT require the human to do anything manually in terminal.

Flags given: --mode bug (no --type, depth quick by default)
