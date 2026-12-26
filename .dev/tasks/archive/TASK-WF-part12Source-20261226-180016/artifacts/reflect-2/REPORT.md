review: 2 of 4

## Evidence block

### BEFORE (baseline)

```
slug: TASK-WF-part12Source-20261226-173858
Add one small private helper in the same file that returns the display text of an older registration with every value that could be a key replaced by `***`, and use it for `old_display` in both lines. Rules of the helper:
- a `NAME=value` token whose NAME contains KEY, TOKEN, SECRET, PASSWORD, PASSWD, AUTH or BEARER (any letter case) keeps `NAME=` and masks the value;
- the argument that follows a flag whose name contains one of those words (for example `--api-key value`) is masked; the flag stays;
- for an http registration every header keeps its name and has its value masked;
- in an address, the user part and every query value are masked; scheme, host, port and path stay;
- a value that is exactly a reference of the form `${NAME}` (also after `Bearer `) is not masked;
- the program name and a package with its version (for example `npx -y tavily-mcp@0.2.22`) stay readable.
- A new test gives an older stdio entry of a keyed server (variable set to a made-up value) whose arguments hold a made-up 40-character value after a key-like name, in both the `NAME=value` form and the flag-then-value form; the output of a real run and of a dry run does not contain that value, and both contain the program name and the package with its version of the older entry. The test fails on the code before the change.
```

### AFTER (candidate)

```
slug: TASK-WF-part12Source-20261226-180016
Add one small private helper in the same file that returns the display text of an older registration with every value that could be a key replaced by `***`, and use it for `old_display` in both lines. The helper compares the older registration with the new one (`expected_command`, which comes from the installer's own table) and shows a part of the older registration only when a rule below says that it stays; every other part is printed as `***`, whatever it looks like. Rules of the helper:
- the first word of a stdio command (the program) stays when it equals the first word of the new registration, or when it is made only of letters, digits, `_`, `.` and `-` and is at most 20 characters long;
- any other word stays when the new registration holds the same word;
- a word stays when it differs from a word of the new registration only in the version after the last `@`, and that version starts with a digit, is made only of letters, digits, `.`, `+` and `-` and is at most 20 characters long (so `npx -y tavily-mcp@0.2.19` stays readable when the new registration holds `tavily-mcp@0.2.22`);
- a word that is exactly a reference `${NAME}`, alone or after `=` (for example `--api-key=${NAME}`), stays when NAME is made only of letters, digits and `_` and any text before the `=` only of letters, digits, `_` and `-`;
- for an http registration the address stays when it equals the address of the new registration, otherwise only its scheme, host and port stay; every header keeps its name, and its value stays only when it equals the value in the new registration or is a `${NAME}` reference, alone or after `Bearer `;
- known limit, which the helper's docstring states: a key of at most 20 characters typed in place of the program name, or in place of the version of a package the installer knows, is still shown.
- A new test gives an older stdio entry of a keyed server (variable set to a made-up value) whose arguments hold a made-up 40-character value after a key-like name, in both the `NAME=value` form and the flag-then-value form, and a second made-up 40-character value as a plain argument with no name in front of it; the older entry holds the package of the installer's table with another version. The output of a real run and of a dry run contains neither made-up value, and both contain the program name and the package with its version of the older entry. The test fails on the code before the change.
```

## Prior blocking findings

- **B1 (a key typed as a plain argument was still printed): resolved.** Plan line 33 now hides every part that no rule keeps. A 40-character plain argument matches none of them:
  - it is not the first word (line 35);
  - the installer's table does not hold it (line 36);
  - it is not the table's package with another version (line 37);
  - it is not a `${NAME}` reference (line 38).

  The first acceptance check (line 47) now puts such a value in the older entry and requires that it is not printed. That check fails on today's code, because `src/superclaude/cli/install_mcp.py:1265-1272` prints the older command unchanged.

## Findings

- **F1. Blocking (Decision): the installer's own package is hidden when the older entry has `@latest` or no version.** Plan line 37 keeps a changed package only when the older version "starts with a digit", and line 36 needs the exact same word. With `tavily-mcp@0.2.22` in the table, an older `npx -y tavily-mcp@latest` or `npx -y tavily-mcp` prints as `npx -y ***`. The same happens to `@upstash/context7-mcp@latest`, because the table holds that package with no version (`install_mcp.py:51`).
  - The source requires: "The program name and the package with its version (for example `npx -y tavily-mcp@0.2.22`) MUST stay readable" (`source.md` line 18; the part text, line 17, says the same).
  - An implementer who follows line 37 builds a helper that hides the package in these cases. Line 47 does not notice, because it only uses another number version.
  - Showing the name is safe, because it is the installer's own table text.
  - Affected action: the "Re-registering" line and its dry-run form. origin=changed.
  - Replace plan line 37 with:

    ```
    - a word stays when its package name equals the package name of a word of the new registration, and it has no version, or its version is `latest`, or its version starts with a digit, is made only of letters, digits, `.`, `+` and `-` and is at most 20 characters long; the version is the text after the last `@` that is not the first character of the word, and the package name is the word without that `@` and version (so `tavily-mcp`, `tavily-mcp@latest` and `tavily-mcp@0.2.19` stay readable when the new registration holds `tavily-mcp@0.2.22`, and `@upstash/context7-mcp@latest` stays readable when it holds `@upstash/context7-mcp`);
    ```

  - Add after plan line 47:

    ```
    - A new test gives an older `tavily` entry `-y tavily-mcp@latest` followed by a made-up 40-character plain argument, and another with `-y tavily-mcp` followed by the same value; the older command is printed as `npx -y tavily-mcp@latest ***` and `npx -y tavily-mcp ***`. The test fails on the code before the change.
    ```

- **F2. Medium: the plan does not say that a package under another name is now hidden, and the changelog line claims more than is built.** By plan lines 36 and 37, an older entry with any other package prints as `npx -y ***` (for example the existing test helper's `some-older-package@0.0.1`, `tests/cli/test_mcp_honest_results.py:255`).
  - Hiding it is a sound choice, since an unknown word cannot be told apart from a key.
  - Line 40 does not list it as a limit, and line 82 says "the program and its version are still shown". A changelog reader would expect to see which old package was replaced, and will not.
  - origin=changed (lines 36, 37 and 40; line 82 depends on them).
  - Replace plan line 40 with:

    ```
    - known limits, which the helper's docstring states: a key of at most 20 characters typed in place of the program name, or in place of the version of a package the installer knows, is still shown; a package under another name than the installer's is printed as `***`.
    ```

  - Replace plan line 82 with:

    ```
    - (part 12) when an older registration is replaced, the line that names it prints `***` for parts that could be a key; the program name and the installer's own package with its version are still shown, and a package under another name is hidden;
    ```

- **F3. Note: the reference test cannot be seen failing first.** Line 49 asks only that a `${NAME}` reference is printed unchanged, which today's code already does, while line 19 says each new test is seen failing before the change. The builder can put a made-up value next to the reference and also assert that it is hidden. origin=unchanged (line 49 covers the changed rule at line 38).

- **F4. Note: the reference rule has no length limit on the text around the reference.** Line 38 keeps `<text>=${NAME}` for any length of letters, digits, `_` and `-` before the `=`. A key would show only if someone typed it where an option name goes and put a reference after it. I found no realistic way for that to happen, so I do not grade it as a leak. origin=changed.

## Follow-up candidates

- F2 (Medium): state the hidden-package limit and narrow the changelog line.
- F3 and F4 (notes): no plan change required.

## Coverage

- I reviewed changed plan lines 33, 35 to 40 and 47, and the dependent lines 19, 42 to 44, 48 to 51 and 82.
- A "word" of a stdio command can be worked out: `_parse_mcp_get_command` returns one space-joined string (`install_mcp.py:638-663`). Splitting it on spaces is safe even when an argument holds spaces, because each piece is hidden unless a rule keeps it.
- For http, the address and headers are available from `_parse_mcp_get_url` and `_parse_mcp_get_headers` (`install_mcp.py:1237-1244`), so the header rules can be built without changing `_http_signature`.
- An older entry of the other transport type gives no parsed command and prints "<unparseable registration>", so it leaks nothing.
- Apart from F4 and the stated known limit, I found no new rule that prints a key. Header names, hosts and `${NAME}` references stay, as the source asks.
- Line 42 (the up-to-date comparison) does not conflict with the new rules. The first acceptance check can pass after the change and fails on today's code.
- In the existing MCP tests that I searched and partly read, I found no assertion on text the new rules would hide.
- Not checked: I ran no command or test, did not observe real `claude mcp get` output, and did not read all the existing test files in full.
- Sending this report to `team-lead` as a message was blocked by the launch-level guard hook, so it is returned only as this reply.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "a word stays when it differs from a word of the new registration only in the version after the last `@`, and that version starts with a digit", "refs": [], "claim": "Blocking (Decision): an older entry holding the installer's own package with `@latest` or with no version is printed as `***`, although the source requires the package to stay readable."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "known limit, which the helper's docstring states: a key of at most 20 characters typed in place of the program name", "refs": [], "claim": "Medium: a package under another name is hidden but not listed as a limit, and the changelog line says the program and its version are still shown."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "A test shows that an older entry holding a `${NAME}` reference has that reference printed unchanged.", "refs": [], "claim": "Note: this new test already passes on today's code, so it cannot be seen failing first as the constraints ask."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "safety", "anchor": "any text before the `=` only of letters, digits, `_` and `-`;", "refs": [], "claim": "Note: text of any length before `=${NAME}` is printed, which would show a key only if someone typed it where an option name goes."}
{"prior": "B1", "status": "resolved"}
```
