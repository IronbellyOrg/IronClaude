model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | Attempt 2 removed bold and italic marks before the line number and never looked again (attempt-2.diff:47). `**src/a/b.py**:42` therefore kept its stars and was dropped as a wildcard (attempt-2.diff:50-51, review-2.md:9). It also removed marks only when both ends were on the same word (attempt-2.diff:35), so `**see src/a/b.py**` fails the same way. | Remove paired marks from the whole text first, with one scanner. Then trim end punctuation and line numbers until nothing changes. Test every combination of mark, box, line number and end punctuation. |
| T3.AC2 | Both patterns treat an underscore before the word or `#` as part of a word (attempt-2.diff:24, attempt-2.diff:26). `_Fixes #12_` became a mention and `_#12_` was lost (review-2.md:10). | Read numbers from the same mark-free text, with one pattern that decides closing or mention. Test every closing word with every mark and position. |
| T3.AC3 | Not missed: met in attempt 2 (review-2.md:7). | Restore attempt-2.diff:68-94 and its tests unchanged. |
| T3.AC4 | Not missed: met in attempt 2 (review-2.md:8). The logs must be made again because both files are reverted. | Save a new failing run before the code, and a new passing run after it. |

differs-by: Markdown marks are resolved once, over the whole text, by a scanner that pairs opening and closing marks and knows code, blocks and `__name__` folders. Both readers then work on that plain text. Earlier attempts handled marks word by word, or inside each pattern.

steps:

1. **Restore the old tests.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, append the added lines attempt-2.diff:103-267 unchanged (without the leading `+`). `itertools` and `pytest` are already imported there.

2. **Add the combination tests** at the end of the same file:

```python
# Every written form the text rules handle, tested in every combination.
MARK_PAIRS = [
    ("", ""), ("**", "**"), ("__", "__"), ("*", "*"), ("_", "_"), ("~~", "~~"),
    ("~", "~"), ("***", "***"), ("**_", "_**"), ("_**", "**_"), ("~~**", "**~~"),
]
BOXES = ["%s", "`%s`", "(%s)", '"%s"', "[%s](https://example.com/a/b)", "<b>%s</b>"]
LINE_FORMS = [
    "", ":42", ":42:7", ":42-50", ":L42", "#L42", "#L10-L20", "#L10-20", "#L3C1-L4C9",
]
END_FORMS = ["", ".", ",", ":", ";", "!", "?", "..."]
PATH_NAMES = [
    "src/a/b.py", "src/a_b.py", "src/__init__.py", ".dev/x.md",
    "__tests__/a_b/__snapshots__",
]
IGNORED = [
    "/etc/passwd", "~/.claude/RULES.md", "C:/x/y.py", "../x/y.py", "src/../y.py",
    "src/..", "src/*.py", "src/*", "src/**", "src/a?.py", "**/y.py",
    "src/{a,b}/c.py", "src/[ab]/c.py", "src/<name>/c.py",
    "https://example.com/a,b/c", "www.example.com/a/b", "github.com/x/y",
]


@pytest.mark.parametrize("name", PATH_NAMES)
def test_t3_every_mark_box_line_number_and_end_gives_the_bare_path(name):
    c, wrong = C(), []
    for (left, right), box, line, end in itertools.product(
        MARK_PAIRS, BOXES, LINE_FORMS, END_FORMS
    ):
        for text in (
            left + box % (name + line) + right + end,
            left + box % name + right + line + end,
        ):
            if c.extract_paths("", "see " + text + " now") != [name]:
                wrong.append(text)
    assert wrong == []


@pytest.mark.parametrize("name", PATH_NAMES)
def test_t3_marks_around_a_whole_phrase_leave_the_path_bare(name):
    c, wrong = C(), []
    for (left, right), phrase in itertools.product(
        MARK_PAIRS, ["see %s", "%s is old", "see %s today", "see\n%s"]
    ):
        text = left + phrase % name + right
        if c.extract_paths(text, "") != [name]:
            wrong.append(text)
    assert wrong == []


@pytest.mark.parametrize("name", IGNORED)
def test_t3_every_mark_box_and_end_keeps_an_ignored_form_ignored(name):
    c, wrong = C(), []
    for (left, right), box, end in itertools.product(MARK_PAIRS, BOXES, END_FORMS):
        text = left + box % name + right + end
        if c.extract_paths("", "see " + text + " now") != []:
            wrong.append(text)
    assert wrong == []


@pytest.mark.parametrize(
    "text, expected",
    [
        ("**src/cli/** and src/cli/.", ["src/cli/"]),
        ("src/a/b.py:42\u201350", ["src/a/b.py"]),
        ("`*.py` and `src/a*`", []),
        ("- *.py\n- lib/a*", []),
        ("tests/test_*.py, src/test_*", []),
        ("```\n*.py\nsrc/a*\n```\n**lib/m.py**:3", ["lib/m.py"]),
        ("|**src/a/b.py**:4|https://example.com/x|lib/m.py|", ["lib/m.py", "src/a/b.py"]),
        ("one<br/>two", []),
    ],
)
def test_t3_code_blocks_tables_and_wildcards_next_to_marks(text, expected):
    assert C().extract_paths("", text) == expected


@pytest.mark.parametrize(
    "word",
    ["close", "closes", "closed", "fix", "fixes", "fixed", "resolve", "resolves",
     "resolved"],
)
def test_t3_every_closing_word_mark_and_gap_gives_a_closing_number(word):
    c, wrong = C(), []
    for (left, right), gap, end, shown in itertools.product(
        MARK_PAIRS, [" ", "  ", "\t"], END_FORMS,
        [word, word.capitalize(), word.upper()],
    ):
        for text in (
            left + shown + gap + "#12" + right + end,
            left + shown + right + gap + "#12" + end,
            shown + gap + left + "#12" + right + end,
        ):
            if c.closing_and_mentions("", "This " + text) != ([12], []):
                wrong.append(text)
    assert wrong == []


def test_t3_every_mark_around_a_plain_number_gives_a_mention():
    c = C()
    for (left, right), end in itertools.product(MARK_PAIRS, END_FORMS):
        for number in ("#12", "IronbellyOrg/IronClaude#12", "ironbellyorg/ironclaude#12"):
            text = "see " + left + number + right + end
            assert c.closing_and_mentions(text, "") == ([], [12]), text


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Fixes#12", ([12], [])),
        ("Fixes #12\r\nmore", ([12], [])),
        ("pre_fixes #12", ([], [12])),
        ("hot-fix #12", ([], [12])),
        ("**Fixes:** #12", ([], [12])),
        ("Fixes IronbellyOrg/IronClaude#12", ([], [12])),
        ("my-IronbellyOrg/IronClaude#12", ([], [])),
        ("colour #12ab34 and &#12;", ([], [])),
    ],
)
def test_t3_neighbours_of_the_closing_and_number_forms(text, expected):
    assert C().closing_and_mentions("", text) == expected
```

3. **Save the failing run** before touching `collect.py`. Run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` from the checkout root and save its output as `artifacts/t3-red.log` in the package folder. The Task 3 tests must fail because the functions do not exist.

4. **Restore the unchanged parts of `collect.py`** (same folder):
   - Add `"renamed",` as the last entry of `_USED_KINDS` (attempt-2.diff:9).
   - At the end of the file, add the code of step 5.
   - After it, restore attempt-2.diff:68-94 unchanged.
   - Do not restore attempt-2.diff:19-65. Step 5 replaces it, including `UNREADABLE`.

5. **Add the new text reader:**

```python
# Text rules of side B: paths named in an issue, closing words in a pull request.
# Bold, italic and strike-through marks are taken out of the whole text first, so
# both rules read the words as a page shows them. Forms handled:
#   marks         * ** *** _ __ ~ ~~ and nestings, around a word or a phrase
#   left as text  code spans, fenced code, __name__ next to a slash
#   line numbers  :42 :42:7 :42-50 :L42 #L42 #L10-L20 #L3C1-L4C9
# shortcut: marks of unequal length (***a** b*) and backslash escapes stay as
# written, extend _TOKEN if real issues use them.
UNREADABLE = "unreadable"
_MARKS = "*_~"
_TOKEN = re.compile(
    r"(?P<fence>^[ \t>]*(?P<bar>`{3,}|~{3,})[^`\n]*(?:\n|\Z)"
    r"(?:.*?^[ \t>]*(?P=bar)[`~]*[ \t]*$|.*))"
    r"|(?P<code>(?<!`)(?P<ticks>`+)(?!`)(?:(?!\n[ \t]*\n).)+?(?<!`)(?P=ticks)(?!`))"
    r"|(?P<end>\n(?=[ \t>]*(?:\n|\||(?:[-+*]|[0-9]+[.)]|#{1,6})[ \t])))"
    r"|(?P<name>(?<=/)__[A-Za-z0-9]\w*?__|__[A-Za-z0-9]\w*?__(?=/))"
    r"|(?P<mark>_+?(?=__[A-Za-z0-9]\w*?__/)|\*+|_+|~+)",
    re.M | re.S,
)
_INSIDE_WORD = re.compile(r"[A-Za-z0-9/.-]")
_WORD_GOES_ON = re.compile(r"[A-Za-z0-9/]|[.-][A-Za-z0-9]")
_ONE_PATH = re.compile(r"[\w./-]+")

_CHUNK_BREAK = re.compile(r"[\s`\"'()|]+")
_WORD_BREAK = re.compile(r"</?\w+/?>|[\[\]<>{},;=]+")
_NAME_SLOT = re.compile(r"/\$?[<\[{]\w|\w\{")  # src/{a,b}/c, src/[ab], src/<name>/c
_WEB = re.compile(
    r"(?<![\w+.-])[\w+.-]*://"
    r"|(?<![\w./-])(?:www\.|(?:[\w-]+\.)+(?:com|org|net|io|dev|ai)[:/])",
    re.I,
)
_END_MARKS = re.compile(r"(?<![/.])[.:!?]+$|(?<=/)[.:!?]$")
_LINE_NUMBER = re.compile(
    r"(?::L?|#L)[0-9]+(?:C[0-9]+)?(?:[-\u2013:]L?[0-9]+(?:C[0-9]+)?)*$", re.I
)
_ROOTED = re.compile(r"[/~$]|[A-Za-z]:[/\\]")

_NUMBER = re.compile(
    r"(?<![A-Za-z0-9_&])_*"
    r"(?:(?<![A-Za-z0-9]-)(close[sd]?|fix(?:es|ed)?|resolve[sd]?)[^\S\n]*_*"
    r"|(?<![A-Za-z0-9/.-])%s)?"
    r"#([0-9]+)(?![A-Za-z0-9])" % re.escape(REPO),
    re.I,
)


def _plain(text):
    """The text without its paired bold, italic and strike-through marks."""
    text = re.sub(r"\r\n?", "\n", text or "")
    waiting, hidden = [], []  # opening marks not closed yet / spans to leave out
    for token in _TOKEN.finditer(text):
        if token.lastgroup in ("fence", "end"):
            waiting.clear()  # marks never pair across blocks
        if token.lastgroup != "mark":
            continue
        run, start, end = token[0], token.start(), token.end()
        left, right = start, end
        while left and text[left - 1] in _MARKS:
            left -= 1
        while right < len(text) and text[right] in _MARKS:
            right += 1
        after = text[right : right + 2]
        opener = next((w for w in reversed(waiting) if w[0] == run), None)
        if (
            opener
            and not text[start - 1].isspace()
            and not _WORD_GOES_ON.match(after)
            # a star after a slash is a wildcard, unless the pair wraps one path
            and (
                run[0] != "*"
                or text[start - 1] != "/"
                or _ONE_PATH.fullmatch(text, opener[2], start)
            )
        ):
            hidden += [opener[1:], (start, end)]
            del waiting[waiting.index(opener) :]
        elif (
            not _INSIDE_WORD.match(text[left - 1 : left])
            and text[end : end + 1].strip()
            and not (run[0] == "*" and after[:1] == "/")
        ):
            waiting.append((run, start, end))
    kept, at = [], 0
    for start, end in sorted(hidden):
        kept.append(text[at:start])
        at = end
    return "".join(kept) + text[at:]


def _trim(word):
    """A word without end punctuation and line number, in whatever order they stand."""
    while True:
        shorter = _LINE_NUMBER.sub("", _END_MARKS.sub("", word))
        if shorter == word:
            return word
        word = shorter


def extract_paths(title, body):
    """The file paths written in an issue's title and body, sorted, no duplicates."""
    paths = set()
    for text in (title, body):
        for chunk in _CHUNK_BREAK.split(_plain(text)):
            if _NAME_SLOT.search(chunk):
                continue
            for word in _WORD_BREAK.split(_WEB.split(chunk, maxsplit=1)[0]):
                word = _trim(word)
                if "/" not in word or _ROOTED.match(word) or ".." in word:
                    continue
                if "*" in word or "?" in word:
                    continue
                paths.add(word)
    return sorted(paths)


def closing_and_mentions(title, body):
    """(closing_numbers, mention_numbers) of a pull request's title and body."""
    closing, mentions = set(), set()
    for text in (title, body):
        for match in _NUMBER.finditer(_plain(text)):
            (closing if match[1] else mentions).add(int(match[2]))
    return sorted(closing), sorted(mentions)
```

6. **Save the passing run.** Run the same pytest command and save its output as `artifacts/t3-green.log`. If a combination fails, the test prints the exact text. Correct the scanner or the shared pattern, and do not remove the combination or add a branch for one text. Then run `uv run ruff check` on both files.

7. **Record these choices in the approach note**, so the reviewer sees they are deliberate:
   - Home paths (`~/`, `$HOME/`) and drive letters count as absolute, which settles review-2.md:13.
   - `__tests__/unit/__snapshots__` keeps its underscores (review-2.md:12), and the long form of this repository matches in any letter case (review-2.md:11).
   - `Fixes: #12`, `` Fixes `#12` `` and `Fixes [#12](...)` stay mentions, because a visible character or a code or link mark stands between the word and the number.
   - A pytest name (`tests/x.py::test_a`), a heading link (`docs/a.md#part`) and a leading `./` are kept as written, because the rule strips only a line number.
   - A web address without `://` or `www.` is recognised only for the endings com, org, net, io, dev and ai.
   - `**see docs/**` is read as a wildcard. `*.py and lib/a*` in one paragraph outside code is read as italics.

8. **Know what is unproven.** I had no way to run code, so I checked the patterns and tests only by reading them through. The runs in steps 3 and 6 are the first real proof.
