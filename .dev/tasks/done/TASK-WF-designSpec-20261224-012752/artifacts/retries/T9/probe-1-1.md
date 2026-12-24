a6c29cd4e22440caf15908e150fcfd09e5842e51

family=refusal-log-line-count
defect form: the page states how many log lines something writes and leaves out other lines the proxy writes for it.
command: grep -n -i -E 'one line|adds a line|exactly one' docs/reference/model-aliases.md
before:
44: (issue-worker tier rules; unrelated)
82: "requiring exactly one `REQUEST` line in the call's window" (2026-11-30 observation; unrelated)
238: "No model request is sent, and the log gets one line, `STAND-IN refused asked=<name> agent=<id>: <reason>`."
260: "A passed-over GLM slot adds a line that says so."
280: (role-eval pilot validity rule; unrelated)
coupled sites: docs/reference/model-aliases.md:260 (says a line is added, claims no total; stays).
after:
after: 44, 82, 280 unchanged and unrelated; 260 unchanged; 238 no longer matches (now says each refusal writes one `STAND-IN refused` line and that a mistyped name writes other lines before it).
