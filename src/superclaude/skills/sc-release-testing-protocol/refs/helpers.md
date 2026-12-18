# Wave 2: briefing a helper agent and driving a live Tier C session

Loaded in wave 2 of `SKILL.md` together with `refs/run.md`; `ROLES` and `<skill base>` are defined there. A helper is optional: this session may run every Tier A and Tier B step itself, and then the first section does not apply. Only this session posts.

## Briefing a helper agent

- One helper runs one row and nothing else. It posts nothing, files no issue and runs no script of this skill; it hands back one result file and stops.
- The brief carries: the row id, the path of the step file at the candidate commit, the one result file path the helper saves to (a new file in a private folder made with `mktemp -d`, never inside the checkout), the live staging head in full for the first line of that file, and the trust rule of `refs/run.md` word for word. It carries no token and no command to run beyond the step file.
- A helper runs Tier A and Tier B only. A Tier C step needs a live session (below), so a helper never starts one.
- Copy this brief and fill the values in angle brackets:

```text
You run one row of a release test: row <id>. Your step file is <step file path>, as it is at the candidate commit. Run its Tier A and Tier B steps in order, one shell per tier, in a throwaway HOME and never the real one.
Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
You cannot reach the owner: name that step in your result file instead, and the session that sent you tells the owner.
Post nothing anywhere and file no issue: only the session that sent you posts. Run this one row and no other.
Save one result file at <result file path>. Its first line is RESULT <id> <sha> PASS|FAIL|SKIP, then who ran it and where, each command with its exit code and a path to its output, then one FINDING line per finding, in the form of the evidence file of the session. Never put an environment value or a token in it.
```

- When the helper is done, this session opens the result file and checks its first line against the form of `refs/run.md` (`RESULT <id> <40-hex> PASS|FAIL|SKIP`, the id of the row, the live staging head in full) before it posts anything. A file that fails the check is not posted: ask the helper to correct it, or run the row again. This session also looks for a command the trust rule forbids and for secret-like text, grades each finding itself as `refs/run.md` says, and then posts the result as `refs/run.md` says.

## Rows that share a scratch folder

The step files of `G02` and `G04` share one fixed scratch folder by design:

```text
/tmp/d06
```

Run `G02` and `G04` one after the other, in that order, by the same helper (or by this session). The step file of `G04` uses the folder `G02` left in place and builds it only when it is gone. So these two rows are never run at the same time: not by two helpers, and not by a helper and this session. The same holds for their Tier C rows.

## Driving a live Tier C session

This applies to every `GnnC` row and to every other row whose step file says it needs an interactive session: parts 2 and 3 of safety row A5. A live session is never started with `claude -p` or `claude --print`.

- Who starts it: a person, or an agent that can drive an interactive session (for example through an Orca terminal). It starts `claude` in the folder the step file names, with the candidate installed in a throwaway HOME, never the real one. Whether an agent can drive such a session is UNVERIFIED: the design plans on the owner's waiver for it, and a first-run screen of a fresh HOME may block an agent.
- The installed commit: read it with `git rev-parse HEAD` in a clone of the candidate, when there is one; an install made from a git URL or from a `git archive` has no clone (the `SOURCE:` line of `docs/testing/release/e2e-install.sh` says which: `SOURCE: git-url` or `SOURCE: local-archive`), so there use the commit id that was given to that script. Compare it with the live staging head; read the version with `superclaude --version`. Both go into the evidence file. When the session is a stand-in with the candidate installed, because the Coder test template does not exist yet, the evidence line says `where=stand-in` and says the pin check was skipped. When a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's statement (`where=stand-in` or where it ran).
- The steps: type each prompt exactly as the step file gives it, wait for the screen, then run the shell check the step names. Paste each typed prompt and its screen result into the evidence file, then the check and its exit code.
- The evidence comes back as that file, from the person or the agent that drove the session, into this session. This session puts it in the form of `refs/run.md`, grades the findings, and posts it as `refs/run.md` says; the driver posts nothing.
- When nobody can drive a session, the `GnnC` rows stay `MISSING`, and only the owner's waiver (`refs/run.md`) covers them. Row A5 needs an interactive session for parts 2 and 3: without one it stays `MISSING`, and a safety row is never waived.
