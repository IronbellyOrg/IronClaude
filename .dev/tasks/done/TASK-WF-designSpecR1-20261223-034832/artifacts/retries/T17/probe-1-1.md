30a27e6a38728796d7a4d0d6f27dc869807c1657

## Family: unsanitized-spool-write

defect form: an instruction writes raw output into the spool with no step that removes secrets.

command:

```
grep -rn -E -e '> <spool>|auggie-raw|stdout_path|--from|move the transcript' -- src/superclaude/skills/sc-reflect-protocol/SKILL.md src/superclaude/skills/sc-auggie-review-protocol/SKILL.md src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md src/superclaude/skills/sc-post-release-protocol/SKILL.md
```

before:

```
src/superclaude/skills/sc-reflect-protocol/SKILL.md:585:`stdout_path` and `stderr_path` name are raw output
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:182:> <spool>/auggie-raw-<chunk>.json
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:182:2>> <spool>/auggie-stderr.log
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:211:capture --kind command --from
src/superclaude/skills/sc-post-release-protocol/SKILL.md:255:capture --kind transcript --from
src/superclaude/skills/sc-post-release-protocol/SKILL.md:255:move the transcript to `.dev/evidence/post-release-<version>/` 
```

coupled sites: reflect rule (g); auggie invocation block, exit criteria, parse step, cold-start note; tests/skills/test_raw_output_spool_wording.py. Troubleshoot and post-release move with capture --from or scrub before saving, so they are not affected.
after:

```
src/superclaude/skills/sc-reflect-protocol/SKILL.md:585:A spool file never holds a secret: before writing either log, replace every token, password, API key, private key or other credential in it with `[REDACTED]`
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:186:capture --kind command --from "$raw"
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:187:capture --kind command --from "$err"
```
