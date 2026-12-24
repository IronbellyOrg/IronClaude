pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 1: Define the six request forms
Acceptance criteria:
- `tests/skills/test_issue_jev_forms.py` pins, on small fixtures, the request body of `B` (state keys, the pointer, 32 issues a request, ascending order, at most 128 questions) and that the four question texts of `B` equal `settings.jev_questions` of the study's manifest word for word.
- The same file covers the question set of `C`, both passes of `D` including an answer of exactly 0.05, the entry of `E` with and without list items, with a fenced list and a list inside an HTML comment that must both be ignored, and with a marker that has no space after it, the texts of `F`, and a secret-like line being left out.
- The module opens no network connection and starts no subprocess that calls a model.
Steps:
1. Recreate jevforms.py and its test from attempt-2.diff, changing only what follows.
2. Delete _FENCE; import MarkdownIt; add _BLOCKS = MarkdownIt("commonmark").disable(["code", "html_block", "inline"]).
3. outside_fences takes the fenced line ranges from _BLOCKS.parse, after making every line end a newline, and splits on newline only.
4. Add the plain-line case for a fence after a list marker, and a test that inline triple backticks and a never-closed fence in a list item keep the later item.
5. Run the two test and lint commands.
differs-by: an installed Markdown parser decides what a code fence is, in place of a hand-written pattern
