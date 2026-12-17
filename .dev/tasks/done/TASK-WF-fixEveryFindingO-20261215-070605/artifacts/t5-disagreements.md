# Disagreements the parity corpus found between release.sh and scripts/release_prep.py (Task 5)

Found by running the corpus before any shell change (nine rows), each fixed in `release.sh` to match the Python:

| Leg | Corpus row | Python | Shell before | Shell change |
|---|---|---|---|---|
| unreleased | crlf empty | 0 lines | 1 | `unreleased_held` drops a trailing carriage return before counting |
| unreleased | crlf with an entry | 1 | 2 | same |
| source tags | a name that is no release tag | fails | passed | `source_tags_problem` requires every listed name to be `v<N>.<N>.<N>` |
| source tags | a short version name | fails | passed | same |
| source tags | a name that is not a release tag next to the newest | fails | passed | same |
| notes | bracketed lowercase phrase | token on line 1 | none | `notes_token_line` gained the lowercase alternative |
| notes | two references then a bracket | token on line 1 | none | same |
| notes | lowercase at line start | token on line 1 | none | same |
| notes | lowercase in parentheses | token on line 1 | none | same |

One existing test changed meaning: `test_before_prep_a_capital_start_link_is_not_a_template_token` listed `[lower case]` as a non-token; the current Python treats a lowercase bracket of two or more characters as a token, so that row now uses `table[key]` (a subscript after a word character, still no token).

Documented differences that stay: the Python source-tags leg also runs the generator `--check` (design cut 14: a read-only step never runs candidate code); the shell reads a word character as ASCII, the Python as Unicode (a `# shortcut:` comment in `notes_token_line`).
