# Launch guard refusal, 2026-12-27 about 16:58 UTC

Where: the checkpoint step of the retry ladder for task T1. One Bash call held shell variables and the private-index snapshot command. The whole call was refused, so nothing in it ran.

Exact reason text:

> Blocked: a git command that stages or stores ignored files (git add -f, git apply with --index, --cached or -3, git stash -a), or an add, apply or stash command whose options the guard cannot read (a variable, a substitution, a glob or a brace).

The guard's own advice: "Add the files by name without -f ... Write the command with no variable, substitution, glob, brace or $'..' quoting".

What I did: ran the three snapshot commands as separate calls with literal paths and a private index file at /tmp/ic1671/ck/t1.idx. The real index was not touched. No -f.
