# Execution locus card (Wave 1 step 1b)

- PRINT-SITE: a coordinator session's decision not to send a message to a worker; reported in issue 942 as "mistook the grey suggestion 'close it by hand' for text a person had typed". No log line, stack trace or transcript was pasted; the original terminal text is not in the issue.
- RUN-SITE: src/superclaude/core/WORKER-CONTRACT.md:124 (S3 empty prompt), :132 (S11 unknown), :139 (A3 positive idle check), :141 (input veto), :174 (API-error empty prompt), :321/:323-324 (idle-prompt probe) @ the coordinator's Claude session, which applies those written rules to an `orca terminal read --screen --json` result. No code in this repository classifies the prompt; the "idle-prompt probe" is a model judgement on read output.
- SAME-ENV: unknown (the incident session, its Claude Code version and its Orca host are not named)
- OBSERVE-VIA: artifact-file (captured evidence only: the issue text, the contract, and `orca help terminal read`). A live terminal is not reachable from this worktree-level session: the launch-level guard forbids typing into or messaging another session.
- re-run permitted: unknown
