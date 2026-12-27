## In plain words

Background: the launch guard (the hook that limits what this session may run) refused some calls while this plan was being carried out on 2026-12-27.
What each answer does: No answer needed; this is a record.
Risks: none from the record itself.

1. The whole-folder snapshot (`git add -A` into a throw-away index held in a variable). See `snapshot-skipped.md`.
2. A status message sent in the same command as other work: "Blocked: starting or messaging another agent or session (...)". Nothing in that call ran; the message was then sent on its own, which is the normal form.
3. A small edit script whose text held a test helper called `git(...)`: "Blocked: a git or gh command the guard does not recognise (an unknown subcommand, a git alias definition, or a subcommand built from a variable or a substitution), or a line continuation inside a word." No git command would have run; the same edits were made with the file editing tool.
4. A command that listed what the sync check reports and asked for the state of `src` and the local installed copies (`.claude`): "Blocked: touching the launch-level state, the Claude Code settings or hooks, a git configuration file or the git pre-push hook, or reinstalling the hooks." The state query was not run another way; the saved check output was read with the file reading tool.

5. The fresh-copy sync check the coordinator asked for on 2026-12-27. The refused call:

   `mkdir /tmp/ic1671/fresh-1 && git archive --format=tar -o /tmp/ic1671/fresh-1.tar HEAD && tar -xf /tmp/ic1671/fresh-1.tar -C /tmp/ic1671/fresh-1 && make -C /tmp/ic1671/fresh-1 sync-dev > /tmp/ic1671/fresh-1-syncdev.log 2>&1; ... make -C /tmp/ic1671/fresh-1 verify-sync`

   Refusal: "Blocked: a git or gh command the guard does not recognise (an unknown subcommand, a git alias definition, or a subcommand built from a variable or a substitution), or a line continuation inside a word." Nothing in the call ran. The copy was not made another way, so there is no fresh-copy result. The coordinator ran it afterwards: see `t4-verify-sync-fresh-copy.md`.

`make sync-dev` (allowed by task 4 of the plan) ran without a refusal. It writes local installed copies, hooks included, which git ignores; no tracked file outside `.dev/` changed.
