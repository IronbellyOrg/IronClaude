review: 3 of 4

## Evidence block

### BEFORE (baseline)

```
slug: TASK-WF-part12Source-20261226-180016
- a word stays when it differs from a word of the new registration only in the version after the last `@`, and that version starts with a digit, is made only of letters, digits, `.`, `+` and `-` and is at most 20 characters long (so `npx -y tavily-mcp@0.2.19` stays readable when the new registration holds `tavily-mcp@0.2.22`);
```

### AFTER (candidate)

```
slug: TASK-WF-part12Source-20261226-180703
- a word stays when its package name equals the package name of a word of the new registration, and it has no version, or its version is `latest`, or its version starts with a digit, is made only of letters, digits, `.`, `+` and `-` and is at most 20 characters long; the version is the text after the last `@` that is not the first character of the word, and the package name is the word without that `@` and version (so `tavily-mcp`, `tavily-mcp@latest` and `tavily-mcp@0.2.19` stay readable when the new registration holds `tavily-mcp@0.2.22`, and `@upstash/context7-mcp@latest` stays readable when it holds `@upstash/context7-mcp`);
- A new test gives an older `tavily` entry `-y tavily-mcp@latest` followed by a made-up 40-character plain argument, and another with `-y tavily-mcp` followed by the same value; the older command is printed as `npx -y tavily-mcp@latest ***` and `npx -y tavily-mcp ***`. The test fails on the code before the change.
```

## Prior blocking findings

- **F1 (the installer's own package was hidden with `@latest` or no version): resolved.** Plan line 37 now keeps the package in all three cases:
  - `tavily-mcp` has no version, and its name matches the table's `tavily-mcp@0.2.22`.
  - `tavily-mcp@latest` has the version `latest` and the same name.
  - `@upstash/context7-mcp@latest` matches the table's `@upstash/context7-mcp` (`src/superclaude/cli/install_mcp.py:51`), because a leading `@` does not start a version.

  The new check at plan line 48 covers the first two cases.

## Findings

- **G1. Note: the new test bullet does not say that the key variable must be set.**
  - Plan line 47 says "(variable set to a made-up value)". Line 48 does not.
  - The test fixture deletes `TAVILY_API_KEY` (`tests/cli/test_mcp_honest_results.py:28`). With it unset, `install_mcp.py:1257-1261` returns before the re-register line is printed.
  - A test written without setting it would still fail after the change. That failure is obvious, and setting the variable as line 47 does fixes it. No product behaviour changes.
  - origin=changed.
- **G2. Note: release tags other than `latest` are still hidden.**
  - By plan line 37, an older `@playwright/mcp@next` or `tavily-mcp@beta` prints as `***`, because the version neither equals `latest` nor starts with a digit.
  - This errs on the safe side. The source asks for the package "with its version" to stay readable (`source.md` line 18), and a tag is not a version number.
  - origin=changed.

## Follow-up candidates

- G1 and G2 (notes). No plan change is required.

## Coverage

- **Changed text:** I reviewed plan lines 37 and 48, and the lines that depend on them (19, 34 to 36, 38 to 40, 42, 44, 47, 51 and 83). The slug change is mechanical.
- **Line 48 can pass:** with the variable set, `npx` is kept by line 35, `-y` by line 36, the package by line 37, and the 40-character value by no rule. The printed texts are therefore exactly `npx -y tavily-mcp@latest ***` and `npx -y tavily-mcp ***`. They fit inside the lines printed at `install_mcp.py:1266-1273`.
- **Line 48 fails today:** `install_mcp.py:1265` prints the older command unchanged, so the 40-character value appears instead of `***`.
- **No new key exposure found:** apart from the installer's own names, line 37 adds only `latest` or a version of at most 20 characters. The one stretch of the stated limit is a version stuck onto a non-package word such as `-y` or `--mcp`, which I found no realistic way to type.
- **Wording of line 37:** the only reading that fits its examples is "names match AND (no version, or `latest`, or a number version)".
- **Scoped packages:** the definition of version and name works for them.
- **Not checked:** I ran no command or test, did not use codegraph, and did not observe real `claude mcp get` output. I searched the `*mcp*.py` test files for assertions on the re-register line and found only the two "not in" checks at `test_mcp_honest_results.py:406-407`.
- **Delivery:** sending this to `team-lead` as a message was blocked by the launch-level guard hook, so it is returned only as this reply.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "G1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "A new test gives an older `tavily` entry `-y tavily-mcp@latest` followed by a made-up 40-character plain argument", "refs": [], "claim": "Note: the bullet does not say the key variable is set, so a test written without it fails loudly even after the change until the variable is set."}
{"id": "G2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and it has no version, or its version is `latest`, or its version starts with a digit", "refs": [], "claim": "Note: an older entry using a release tag other than `latest`, such as `@next`, is printed as `***`."}
{"prior": "F1", "status": "resolved"}
```
