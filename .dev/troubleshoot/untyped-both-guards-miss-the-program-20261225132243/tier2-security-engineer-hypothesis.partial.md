<!-- Parent note: this is the first security-engineer return, received cut off by the transport after the start of "## Proposed Fix". The launch guard refuses messaging the agent for the rest, so the lens was dispatched again; the complete card is tier2-security-engineer-hypothesis.md. Kept as received. -->

# Hypothesis: the three `orca`-only name tests are the cause, and the Tier 1 two-flag fix is safe only with two tightenings: a state-reset guard in the awk test and a flag name other than LL_SI

**Agent**: security-engineer
**Tier**: 2
**Timestamp**: 2026-12-25T13:35:02Z
**Cause class**: Security (a guard is bypassed by a program name it does not list)
**Claim class**: `static_defect`
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=src/superclaude/hooks/scripts/launch-level-guard.sh:600 and :645, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host

Paths used below:
- LG = `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh`
- WG = `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`

## Claim

Both guards miss `orca-ide` because producers P1 (LG:600), P2 (LG:645) and P3 (WG:145) compare against the single literal `orca`. For the launch guard, the Tier 1 two-flag fix cannot turn any refusal into an allow: I found no counterexample after tracing every class write and read in LG:514-972. For the worktree guard, the Tier 1 edit `|| b == "orca-ide"` does flip one command from refused to allowed, because WG:145 also wipes the collected arguments and WG:234 can ask for a new command word without finishing the previous `orca` command. The flag name `LL_SI` that Tier 1 proposes already exists in LG as the git subcommand index.

## Evidence

- **E1 (P1, P2: the launch guard only ever adds refusals).**
  - LG:514 `LL_CLASSES=' '` is the only plain assignment; every other write in 527-931 is `+=`.
  - LG:643 `if [ "$LL_SA" = 1 ]; then` is the only read of `LL_SA`; `LL_W1` and `LL_W2` are read only inside 605-631.
  - The decision table LG:947-972 refuses when a class is present, and `ESCAPE` is refused at all four levels (LG:967).
  - With `LL_SA=1` the pattern keeps the literal `orca`, so the block is byte-for-byte today's.
- **E2 (P3: the flip).**
  - WG:145: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`
  - WG:234: `if (match(substr(s, i + 1), /^[ \t]*\)/)) { i += RLENGTH; need[o] = !noc[o]; wrap[o] = ""; parg[o] = 0; return }` (no call to `fin`).
  - Command `orca worktree create() orca-ide status` today: `orca-ide` is not a match, `isorca` stays 1 with a1=worktree and a2=create, and `fin` (WG:102) prints `orca`, so rc 2.
  - Same command with the Tier 1 edit: the second word resets a1 and a2, a1 becomes `status`, so rc 0.
  - The text is a syntax error in bash and a function definition in zsh, so nothing is created, but it is a literal breach of the owner's limit.
- **E3 (name clash).** LG:814 `LL_S= LL_SI=$i LL_HV=0 LL_LV= LL_DG=0`, read at LG:329, 844 and 849. It is always assigned at 814 before those reads, so reuse would work, but one name would carry two meanings in a security control.
- **E4 (word set and base name).**
  - LG:552 `tr -c 'A-Za-z0-9._/=:@+~$;-' ' '` keeps `-` (last in the set), so `orca-ide` stays one word.
  - LG:592 `b=${w##*/}` gives `orca-ide` for `/usr/local/bin/orca-ide` and `~/bin/orca-ide`.
  - WG:86 `base()` splits on `/`, so `b == "orca-ide"` is enough.
  - WG:102 still prints `orca`, so the test at WG:349 and the text at WG:351-357 need no change.
- Parent-captured rows in `tier1-observation.md` (run 1) give the three producers' exit codes; `producers.md` rows P1, P2, P3 are all surviving=yes.

## Proposed Fix

Apply the Tier 1 fix with two changes; everything else stays as Tier 1 (label `orca | orca-ide)` at LG:600, flag split at LG:628, pattern name chosen by flag at LG:643-

[cut off here by the transport]
