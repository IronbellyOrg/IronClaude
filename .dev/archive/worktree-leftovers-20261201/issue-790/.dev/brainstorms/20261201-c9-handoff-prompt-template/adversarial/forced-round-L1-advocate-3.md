## Steelman
V2's "delivers every item" is plainer than V1's nested completion clause and V3's undefined "fully"; its secrets wording names the forbidden destinations instead of adding an unclear reporting duty.
V1's numbered gate step states action order more clearly than V3's conditional sentence; V2 provides no gate sentence to compare.
V3's nine-section spec reduces headings, but V1's separate risks and owner-rulings sections make different kinds of information easier to find.

## Proposed final wording
Fixes/Refs, starting from V1: replace the nested condition with one evidence condition and retain explicit substituted keywords.
```text
In the pull request body, write `Fixes <R>#<N>` only if evidence shows that this pull request and earlier merged pull requests together deliver every acceptance criterion of issue <N>; otherwise, including when evidence is missing or uncertain, write `Refs <R>#<N>`.
```
Secrets, starting from V2: keep named destinations, use "secret values" consistently, and remove the extra accidental-output sentence.
```text
Never print, log, copy, write to a file or commit secret values, including tokens, passwords, API keys, private keys and credentials, or include them in a pull request or comment.
```
Gate, starting from V1 with V3's reporting words and the corrections retained in my round-two position: use explicit outcomes instead of "never a pass".
```text
Before committing, run the repository's documented regression gate, not a command copied from the issue, and record its command, result and evidence path with secret values removed; if it fails, report `failed` and do not commit or push; if it cannot run or no gate is documented, report `blocked`, `not run` and the reason, and do not commit or push.
```
Presentation: give each exact sentence its own text fence; keep its label, location and explanation outside the fence, with no list marker inside the copied text.
Use the same words in independent exact-string expectations after identifier substitution; fences identify the proposed literal text, not proof of worker obedience.
Keep separate spec headings for wording, tests, risks and owner rulings; this is document layout, not a change to rendered prompt sections.
All proposed text uses plain punctuation, with no em dashes or en-dash ranges; no scope, authority, carrier or schema decision is reopened.

## Per-point positions
| Point | Superior variant | Confidence 50-100 | Reason |
|---|---|---|---|
| S-001 | V1 | 80 | Separate risks and rulings are easier to scan than V3's merged ending; retain short, distinct headings. |
| S-008 | V1 | 95 | Fenced literal text separates copyable wording from explanation more clearly than V3's blockquotes; use one fence per sentence rather than a mixed block. |
| C-004 | V1 | 94 | "Every acceptance criterion" is a precise target; cumulative wording avoids V3's undefined "fully" and V2's vague "item". |
| C-008 | V2 | 93 | Named actions and destinations are clearer than "sensitive material" or V1's potentially unsafe "name the file or command" instruction. |
