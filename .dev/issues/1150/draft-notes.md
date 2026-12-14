# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Hook input fields the repo hooks read (session_id, cwd, permission_mode, tool_name, tool_input.command/file_path/skill/isolation, tool_use_id, tool_response, prompt, agent_id, agent_type, transcript_path): src/superclaude/hooks/scripts/launch-level-guard.sh:186-209, launch-job-identity.sh:447-470, run-ledger-record.sh:54-55, freshness-user-prompt.sh:21-24, src/superclaude/skills/ccsession-tag/hooks/session-name.sh:63.
- hooks.json registers no Stop hook and no PostToolUse hook for Agent, Task, Skill or Write; SubagentStop only decrements a counter: src/superclaude/hooks/hooks.json:84-190, freshness-subagent-stop.sh:1.
- The freshness hooks are the only repo example of a hook that builds its own tool-call history (PostToolUse append, PreToolUse read-back with a logged decision): freshness-post-read.sh:52, freshness-pre-edit.sh:68 and :118.
- The launch-level guard already treats `orca worktree rm` as ESCAPE for a governed session but a coordinator is not governed: launch-level-guard.sh:495-506, :391-395.
- The troubleshoot skill's calibrator and validator both have inline fallbacks that an agent can claim by assertion: sc-troubleshoot-protocol/SKILL.md:343, :532, :667-668.
- remediate.py `route()` and `mark()` compute from caller-supplied counts, not from a sealed review record: remediate.py:62-83, :557-608.
- The `sc-spec-panel-stoprule-protocol` skill is installed at ~/.claude/skills/sc-spec-panel-stoprule-protocol/ but is not under src/superclaude/skills/ in this checkout; a source copy is under .dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/sc-spec-panel-stoprule-protocol/. Its stoprule.py has `verify-transcript`, chain-hashed ledger and exit code 6 for tamper (stoprule.py:23, :207-218, :517-528, :1780).
- WORKER-CONTRACT.md WC-17 (line 65) and the Completion paragraph (line 308, "best effort") are cited as precedents for content-bound approval and for the text-pattern limit.
- The IronOrca report's facts under Current Behavior (what was lost, the Orca refusal text, G1 to G9) are quoted from REPORT.md sections 3, 5, 6, 9 and 11.
- Codegraph was not used for this pass (shell hooks are not call-graph indexed); the pass used Read, Grep and Bash listing.
- Assumption: Priority High, not Urgent. The data loss of incident 3 happened in other projects, was partly recoverable from checksum-verified backups, and this issue is a design study; the owner may pull the deletion-scope module forward and raise the priority.
- Assumption: Base branch integration, and commands /sc:workflow then /sc:implement then /sc:pr-submit --monitor 3, because CLAUDE.md names integration as the PR base and the design document is the deliverable.
- Assumption: the design document goes under docs/designs/ because that folder already holds guard design documents (issue-pipeline-guard-g2.md, issue-watcher.md).
- Assumption: a Stop hook can block the agent from ending its turn; nothing in the repo shows it, so the issue body tells the study to confirm it against the Claude Code hooks documentation (context7) before relying on it.
- Assumption: whether the PostToolUse input for Task or Agent carries the subagent_type and a digestible result is not shown by any repo hook; the issue body makes this a first test of the study.
- Assumption: whether bypassPermissions also skips hooks is not known; the IronOrca report says it removes the last review step (G4), which may mean prompts only. The issue body lists it as an open test.
- Assumption: transcript_path is usable as a session tool-call record by a hook; only session-name.sh reads it (SessionEnd), so this is untested.
- Assumption: Jev details (owner's current rulings, spending cap, API shape, the typesafe-ai skill) were not read in this pass; the issue body tells the study to read them first and gives no figures.
- Assumption: issues 1140, 917, 1041 (Decide), 394 (launch-level guard), 346 (review-loop experiments) and 1143 (full-submit guard) are described by their short names from the job brief and the file headers; issues 900 and 698 are listed as named by the requester with their relation unchecked.
- Assumption: a hash chain without a secret key does not stop the same user from rewriting and rehashing the log; the issue body states this as a limit.
- Assumption: Environment uses the Coordinator checkout (6.1.0, commit e20e8cce6, Linux 6.8.0-151-generic) because the description gives no environment.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
