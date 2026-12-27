# Evidence validator reply (helper p13-validator, agent type evidence-validator, sonnet alias)

Saved word for word from the helper's idle notice of 2026-12-27T00:00:54Z.

citations: 47 checked, 46 supported, 1 wrong range, 0 unfounded
inferred rows: 12 checked, 0 mismatch
N2 fix text (draft line 106) | `plan line 24 says "the tests an acceptance check names as failing"` | False. Plan:24 has no such words; it reads "Changed tests are written first and must fail before the product edit of the same task; ..." | `Wording only: plan line 24 should say "the tests an acceptance check names as failing" where it now says "Changed tests".`
N3 fix text (draft line 108) | `plan line 124 says "plain top-level settings"` | False. Plan:124 reads "top-level keys without the catalog", as the draft's own N3 says. | `Wording only: plan line 124 should say "plain top-level settings" where it now says "top-level keys without the catalog".`
M6 | cites `tests/cli/test_install_user_setup.py:1386-1418` for the test that "asserts the download names one fixed version" | Line 1418 is only the `def` line. The docstring is at :1421 and the assertion at :1436. | Use 1386-1436, in both the M6 Evidence line and the findings block (`line_end` 1436).
N1 (Notes text and block claim) | "the source allows the plugin's name only in released changelog lines" | False. source.md:23 also allows release test transcripts and the removal advice in the installation guide. | "Among changelog lines, source line 23 allows the name only in released ones, yet source line 16 requires a new entry under Unreleased."
YAML header, line 13 | "the evidence validator has not run yet" | Contradicts line 5, "the evidence validator ran". | Remove or update that comment.
N4 fix text (draft line 110) | "The executor updates the description when it builds Task 3" | No task says to do this (plan:83-105), and draft line 68 says "No task updates it". | "The executor can update the description when it builds Task 3; the file is in scope (plan line 19)."
Every "replace" instruction quotes the plan exactly on the line given, the "Plan line N becomes" and "append" targets are right, and the listed code lines and four test names check out.
not checked: grades; which model ran each helper; scores and counts in the header and Grounding notes; match scores against `coverage-matrix.json`; the text of the cut-off first reply; no test, installer or lint run. SendMessage was blocked by the launch-level guard, so this reply is the only delivery.
